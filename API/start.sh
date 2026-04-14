#!/bin/bash

# Clinic Management System - Quick Start Script
echo "=========================================="
echo "Clinic Management System - Setup"
echo "=========================================="

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Step 1: Install dependencies
echo -e "\n${YELLOW}Step 1: Installing Python dependencies...${NC}"
cd API
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Dependencies installed${NC}"
else
    echo -e "${YELLOW}⚠ Some dependencies may not have installed${NC}"
fi

# Step 2: Initialize database
echo -e "\n${YELLOW}Step 2: Initializing database...${NC}"
python init_db.py
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Database initialized${NC}"
else
    echo -e "${YELLOW}✗ Database initialization failed${NC}"
    exit 1
fi

# Step 3: Optional - Insert sample data
echo -e "\n${YELLOW}Step 3: Insert sample test data? (y/n)${NC}"
read -r response
if [[ "$response" == "y" ]]; then
    python insert_sample_data.py
    echo -e "${GREEN}✓ Sample data inserted${NC}"
fi

# Step 4: Start the server
echo -e "\n${GREEN}=========================================="
echo "Setup Complete! Starting server..."
echo "==========================================${NC}"
echo -e "\n${YELLOW}Flask server will run on: http://localhost:5000${NC}"
echo -e "${YELLOW}Open another terminal and navigate to UI folder${NC}"
echo -e "${YELLOW}Run: python -m http.server 8000${NC}"
echo -e "${YELLOW}Then visit: http://localhost:8000${NC}\n"

python app.py
