#!/bin/bash
# PatrolIQ Project Setup and Validation Script

set -e  # Exit on any error

echo "🚔 PatrolIQ - Smart Safety Analytics Platform"
echo "=================================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check function
check_command() {
    if command -v $1 &> /dev/null; then
        echo -e "${GREEN}✓${NC} $1 is installed"
        return 0
    else
        echo -e "${RED}✗${NC} $1 is NOT installed"
        return 1
    fi
}

# Step 1: Check prerequisites
echo "📋 Checking Prerequisites..."
echo "---"

check_command python3 || exit 1
check_command pip3 || exit 1

python_version=$(python3 --version)
echo -e "${GREEN}✓${NC} $python_version"

echo ""

# Step 2: Create virtual environment
echo "🔧 Setting up Virtual Environment..."
echo "---"

if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✓${NC} Virtual environment created"
else
    echo -e "${YELLOW}⚠${NC} Virtual environment already exists"
fi

# Activate virtual environment
source venv/bin/activate
echo -e "${GREEN}✓${NC} Virtual environment activated"

echo ""

# Step 3: Install dependencies
echo "📦 Installing Dependencies..."
echo "---"

pip install --upgrade pip setuptools wheel > /dev/null 2>&1
echo -e "${GREEN}✓${NC} pip upgraded"

pip install -r requirements.txt > /dev/null 2>&1
echo -e "${GREEN}✓${NC} Core dependencies installed"

pip install -r streamlit_app/requirements.txt > /dev/null 2>&1
echo -e "${GREEN}✓${NC} Streamlit dependencies installed"

echo ""

# Step 4: Verify project structure
echo "📁 Verifying Project Structure..."
echo "---"

directories=(
    "data"
    "notebooks"
    "src"
    "models"
    "results"
    "config"
    "streamlit_app"
    "docker"
)

for dir in "${directories[@]}"; do
    if [ -d "$dir" ]; then
        echo -e "${GREEN}✓${NC} $dir directory exists"
    else
        echo -e "${RED}✗${NC} $dir directory missing"
        mkdir -p "$dir"
        echo -e "${YELLOW}⚠${NC} Created $dir directory"
    fi
done

echo ""

# Step 5: Check key files
echo "📄 Verifying Key Files..."
echo "---"

files=(
    "requirements.txt"
    "config/config.yaml"
    "src/pipeline.py"
    "streamlit_app/app.py"
    "docker/Dockerfile"
    "README.md"
    ".gitignore"
)

for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo -e "${GREEN}✓${NC} $file exists"
    else
        echo -e "${RED}✗${NC} $file missing"
    fi
done

echo ""

# Step 6: Check Python modules
echo "🐍 Checking Python Modules..."
echo "---"

python3 << 'EOF'
import sys

modules = [
    'pandas',
    'numpy',
    'scikit-learn',
    'streamlit',
    'plotly',
    'mlflow'
]

for module in modules:
    try:
        __import__(module)
        print(f"✓ {module} is available")
    except ImportError:
        print(f"✗ {module} is NOT available")
        sys.exit(1)
EOF

echo ""

# Step 7: Display next steps
echo -e "${GREEN}=================================================="
echo "✅ PatrolIQ Setup Complete!"
echo "==================================================${NC}"
echo ""
echo "📋 Next Steps:"
echo ""
echo "1. 📥 Download Chicago Crime Dataset:"
echo "   curl -o data/crimes.csv \"https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD\""
echo ""
echo "2. 🏃 Run the analysis pipeline:"
echo "   python run_pipeline.py"
echo ""
echo "3. 🚀 Launch the Streamlit application:"
echo "   streamlit run streamlit_app/app.py"
echo ""
echo "4. 📊 Access MLflow dashboard:"
echo "   mlflow ui"
echo ""
echo "5. 🐳 Or deploy with Docker:"
echo "   cd docker && bash build-and-run.sh"
echo ""
echo "📚 Documentation:"
echo "   - README.md - Project overview"
echo "   - INSTALLATION.md - Detailed setup guide"
echo "   - DEVELOPMENT.md - Development guidelines"
echo "   - DEPLOYMENT.md - Deployment instructions"
echo ""
echo "🎯 Quick Links:"
echo "   - Streamlit Docs: https://docs.streamlit.io/"
echo "   - MLflow Docs: https://mlflow.org/docs/latest/"
echo "   - Scikit-learn: https://scikit-learn.org/"
echo ""
