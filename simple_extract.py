import tabula
import pandas as pd
import os

print("Extracting tables from KCSE PDF...")
pdf_path = "2025-KCSE-EXAMINATION-ESSENTIAL-STATISTICS.pdf"

# Try extracting from first page
try:
    tables = tabula.read_pdf(pdf_path, pages=1)
    print(f"Found {len(tables)} tables on page 1")
    
    if len(tables) > 0:
        # Create directory for extracted data
        os.makedirs("extracted_data", exist_ok=True)
        
        # Save each table
        for i, table in enumerate(tables):
            if not table.empty:
                filename = f"extracted_data/table_page1_{i+1}.csv"
                table.to_csv(filename, index=False)
                print(f"Saved: {filename} (shape: {table.shape})")
                
                # Display first few rows
                print(f"\nFirst 3 rows of table {i+1}:")
                print(table.head(3))
                print("-" * 50)
    else:
        print("No tables found on page 1. Trying different extraction method...")
        tables = tabula.read_pdf(pdf_path, pages=1, stream=True)
        print(f"Found {len(tables)} tables with stream method")
        
except Exception as e:
    print(f"Error: {e}")
