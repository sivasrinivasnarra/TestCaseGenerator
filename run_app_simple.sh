#!/bin/bash

echo "🚀 Starting Mobile Test Case Generator..."
echo "📱 Using Claude Opus AI for test case generation"
echo ""

# Deactivate conda environment to use system Python
if [[ "$CONDA_DEFAULT_ENV" != "" ]]; then
    echo "🔄 Deactivating conda environment to use system Python..."
    conda deactivate
fi

# Use system Python explicitly
echo "🐍 Using system Python: /usr/bin/python3"
/usr/bin/python3 -m streamlit run app.py 