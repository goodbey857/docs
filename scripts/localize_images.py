import os
import re
import urllib.request
import urllib.parse
import hashlib
import time

def get_safe_filename(url):
    parsed = urllib.parse.urlparse(url)
    path = parsed.path
    basename = os.path.basename(path)
    
    if "?" in basename:
        basename = basename.split("?")[0]
        
    if not basename:
        basename = "image"
        
    name, ext = os.path.splitext(basename)
    name = re.sub(r'[^a-zA-Z0-9_\-]', '_', name)
    if len(name) > 30:
        name = name[:30]
        
    if not ext or len(ext) > 5:
        ext = ".png"
        
    url_md5 = hashlib.md5(url.encode('utf-8')).hexdigest()[:8]
    return f"img_docs_{url_md5}_{name}{ext}"

def download_image(url, save_path):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    req = urllib.request.Request(url, headers=headers)
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as response:
                content = response.read()
                with open(save_path, 'wb') as f:
                    f.write(content)
            return True
        except Exception as e:
            print(f"  [Attempt {attempt+1}/{max_retries}] Failed to download {url}: {e}")
            if attempt < max_retries - 1:
                time.sleep(1.5)
    return False

def localize_all_images(website_dir):
    base_dirs = [
        os.path.join(website_dir, "docs"),
        os.path.join(website_dir, "versioned_docs"),
        os.path.join(website_dir, "i18n")
    ]
    
    static_img_dir = os.path.join(website_dir, "static", "img", "docs")
    os.makedirs(static_img_dir, exist_ok=True)
    
    md_pattern = re.compile(r'!\[(.*?)\]\(((https?://\S+?))\)')
    html_pattern = re.compile(r'<img\s+([^>]*?)src=["\'](https?://[^"\']+)["\']')
    
    url_to_filename = {}
    all_files = []
    
    print("Scanning for markdown/mdx files...")
    for base_dir in base_dirs:
        if not os.path.exists(base_dir):
            continue
        for root, dirs, files in os.walk(base_dir):
            for file in files:
                if file.endswith(('.md', '.mdx')):
                    all_files.append(os.path.join(root, file))
                    
    all_external_urls = set()
    for file_path in all_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            for match in md_pattern.findall(content):
                all_external_urls.add(match[1])
            for match in html_pattern.findall(content):
                all_external_urls.add(match[1])
        except Exception as e:
            pass
            
    print(f"Found {len(all_external_urls)} unique external image URLs.")
    print("Downloading external images to local static assets...")
    
    downloaded_count = 0
    failed_urls = []
    
    for idx, url in enumerate(sorted(all_external_urls)):
        new_filename = get_safe_filename(url)
        save_path = os.path.join(static_img_dir, new_filename)
        url_to_filename[url] = new_filename
        
        print(f"[{idx+1}/{len(all_external_urls)}] Processing: {url}")
        
        if os.path.exists(save_path):
            print(f"  Already downloaded: {new_filename}")
            downloaded_count += 1
            continue
            
        success = download_image(url, save_path)
        if success:
            print(f"  Successfully saved to {new_filename}")
            downloaded_count += 1
        else:
            print(f"  [ERROR] Failed to download {url}")
            failed_urls.append(url)
            
    print(f"\nDownload complete: {downloaded_count}/{len(all_external_urls)} localized.")
    
    print("Replacing image links globally in all markdown files...")
    modified_files_count = 0
    
    for file_path in all_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                original_content = f.read()
                
            new_content = original_content
            has_changes = False
            
            for url, filename in url_to_filename.items():
                if url in failed_urls:
                    continue
                # 统一重写为 Docusaurus 规范的 /img/docs/ 相对根路径
                local_path = f"/img/docs/{filename}"
                
                if url in new_content:
                    new_content = new_content.replace(url, local_path)
                    has_changes = True
                    
            if has_changes:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                modified_files_count += 1
        except Exception as e:
            print(f"Error updating links in {file_path}: {e}")
            
    print(f"Link replacement complete: {modified_files_count} markdown files updated.")

if __name__ == "__main__":
    # 默认指向当前 website 目录
    default_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if not os.path.exists(os.path.join(default_dir, "package.json")):
        default_dir = os.getcwd()
    localize_all_images(default_dir)
