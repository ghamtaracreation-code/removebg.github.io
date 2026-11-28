# Remove.bg Full Platform Reconstruction

A full-stack, production-grade reconstruction of **[remove.bg](https://www.remove.bg/)** engineered using reverse-engineering analysis, modern full-stack web technologies, and a real AI segmentation engine.

---

## 🚀 Key Highlights & Capabilities

- **Real AI Background Removal**: Powered by `rembg` and `ONNX Runtime` running real pre-trained segmentation networks (`u2netp`, `u2net`, `silueta`). No simulated CSS or mock images.
- **Pixel-Perfect UI/UX**: Faithful reproduction of remove.bg's design system, colors (`#2563EB`, `#D63864`, `#0B1922`), typography, and interactive components.
- **Instant Drag & Drop & Clipboard**: Drag files directly onto the canvas or press <kbd>Ctrl</kbd> + <kbd>V</kbd> anywhere on screen to paste images directly from your clipboard.
- **Sample Playground**: 4 curated 1-click test photos (Portrait, Animal, Product, Sports Car) to immediately test cutouts without uploading your own photo.
- **Before/After Split Comparison Slider**: Interactive draggable divider comparing the original image with the transparent cutout.
- **In-Browser Image Editor**:
  - **Background Replacement**: Solid colors, customizable HTML5 color picker, curated photo library (Nature, Office, Studio, Living Room, Podiums, Gradients), and custom background uploads.
  - **Blur Background**: 4 blur levels (None, Light, Medium, Heavy) applied to the original background behind the isolated foreground subject.
  - **Erase / Restore Brush**: Customizable brush size with real-time HTML5 Canvas alpha mask painting to touch up hair or edges.
  - **Transform & Adjust**: Zoom in/out, fit to screen, rotate 90°, flip horizontally and vertically.
- **Batch Processing**: Upload 10, 20, or 50+ images at once with queue progress tracking, individual downloads, and 1-click **Download All as ZIP**.
- **Official Remove.bg API v1.0 Compatibility**:
  - Exact endpoint: `POST /v1.0/removebg`
  - Accepts `X-Api-Key`, multipart files, image URLs, or base64 data.
  - Returns binary PNG, JPG, WebP, or ZIP (`color.jpg` + `alpha.png`) with standard headers `X-Credits-Charged`, `X-Width`, and `X-Height`.
- **User Account & Credit System**:
  - 50 Free credits on signup.
  - Demo pro account preloaded (`demo@remove.bg` / `demo123`).
  - Pricing plans ($9, $39, $89), interactive credit calculator slider, and pay-as-you-go credit packs.
  - Real database transaction tracking with SQLite.
- **Developer Dashboard**:
  - Generate, reveal, copy, and revoke API keys.
  - Image processing history table.

---

## 🛠 Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Frontend** | React 19, TypeScript, Vite, Tailwind CSS, Lucide Icons, JSZip, FileSaver |
| **Backend** | Python 3.10+, FastAPI, Uvicorn, SQLite3 |
| **AI Engine** | `rembg` (ONNX Runtime CPU / GPU), `u2netp` / `u2net` models |
| **Image Processing** | Pillow (PIL), NumPy, OpenCV-headless |

---

## ⚡ Quick Start on Windows

Double-click `start.bat` in the root directory:

```cmd
start.bat
```

The script will automatically:
1. Verify Python and Node.js environments.
2. Initialize `backend\venv` and install backend requirements.
3. Install frontend dependencies in `frontend\node_modules`.
4. Launch the FastAPI server on port 8000.
5. Launch the Vite frontend dev server on port 5173.
6. Open your default browser to `http://localhost:5173`.

---

## 🔧 Manual Setup Instructions

### 1. Backend Setup

```powershell
# Navigate to project root
cd c:\Users\DELL\Desktop\Remove.bg

# Create virtual environment
python -m venv backend\venv

# Activate virtual environment
.\backend\venv\Scripts\Activate.ps1

# Upgrade pip and install requirements
pip install -r backend\requirements.txt

# Start FastAPI server
uvicorn main:app --host 127.0.0.1 --port 8000 --app-dir backend --reload
```

Backend will be live at:
- **API Server**: `http://localhost:8000`
- **Swagger Documentation**: `http://localhost:8000/docs`

### 2. Frontend Setup

In a new terminal:

```powershell
cd c:\Users\DELL\Desktop\Remove.bg\frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be live at:
- **Web App**: `http://localhost:5173`

---

## 🔑 Demo Account Credentials

Click **"Log in"** and select **"Click here to fill Demo Pro Account"**:
- **Email**: `demo@remove.bg`
- **Password**: `demo123`
- **Pre-generated API Key**: `rmbg_live_demo1234567890abcdef`
- **Starting Balance**: `50 Credits`

---

## 📡 API Usage Example (cURL)

You can call the local API exactly like the official remove.bg service:

```bash
curl -H 'X-Api-Key: rmbg_live_demo1234567890abcdef' \
     -F 'image_url=https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600' \
     -F 'size=auto' \
     -F 'format=png' \
     -f http://localhost:8000/v1.0/removebg -o no-bg.png
```

### Python Example:

```python
import requests

response = requests.post(
    'http://localhost:8000/v1.0/removebg',
    files={'image_file': open('photo.jpg', 'rb')},
    data={'size': 'auto', 'format': 'png'},
    headers={'X-Api-Key': 'rmbg_live_demo1234567890abcdef'},
)

with open('no-bg.png', 'wb') as out:
    out.write(response.content)
print("Credits Charged:", response.headers.get('X-Credits-Charged'))
```

---

## 🧪 Verification & Test Suite

Run the automated integration tests:

```powershell
.\backend\venv\Scripts\python.exe test_integration.py
.\backend\venv\Scripts\python.exe test_web_api.py
.\backend\venv\Scripts\python.exe test_auth_api.py
```

All tests verify real image segmentation, alpha mask compositing, user authentication, credit deduction, and API key authorization.

