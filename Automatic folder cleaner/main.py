import os

def createIfNotExist(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def move(folderName, files):
    for file in files:
        try:
            os.replace(file, os.path.join(folderName, file))
        except Exception as e:
            print(f"⚠️ Skipped {file} — {e}")

if __name__ == "__main__":
    # Get only files (exclude folders + main.py)
    files = [f for f in os.listdir() if os.path.isfile(f) and f != "main.py"]

    # Skip system/hidden files
    safe_files = []
    for f in files:
        if f.startswith(".") or f.lower().startswith("ntuser") or "desktop.ini" in f.lower():
            print(f"🔒 Skipping system file: {f}")
        else:
            safe_files.append(f)

    print("\nAll files found:", safe_files)

    # Create folders
    createIfNotExist('Images')
    createIfNotExist('Docs')
    createIfNotExist('Media')
    createIfNotExist('Movies')
    createIfNotExist('Others')

    # File extensions
    imgExts = [".png", ".jpg", ".jpeg", ".bmp"]
    docExts = [".txt", ".docx", ".doc", ".pdf"]
    mediaExts = [".mp4", ".mp3", ".flv"]
    moviesExts = [".mkv"]

    # Categorize files
    images = [f for f in safe_files if os.path.splitext(f)[1].lower() in imgExts]
    docs = [f for f in safe_files if os.path.splitext(f)[1].lower() in docExts]
    medias = [f for f in safe_files if os.path.splitext(f)[1].lower() in mediaExts]
    movies = [f for f in safe_files if os.path.splitext(f)[1].lower() in moviesExts]

    others = [f for f in safe_files if (
        os.path.splitext(f)[1].lower() not in imgExts + docExts + mediaExts + moviesExts
    )]

    print("\n📁 Sorting summary:")
    print("Images:", images)
    print("Docs:", docs)
    print("Media:", medias)
    print("Movies:", movies)
    print("Others:", others)

    # Move files safely
    move("Images", images)
    move("Docs", docs)
    move("Media", medias)
    move("Movies", movies)
    move("Others", others)

    print("\n✅ Files organized successfully!")
