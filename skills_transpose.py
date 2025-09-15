import pandas as pd
import sys

def transpose_skills(input_file, output_file=None):
    """
    Transform skills data from wide format to long format.
    
    Args:
        input_file (str): Path to input CSV file
        output_file (str): Path to output CSV file (optional)
    """
    
    try:
        # Read the CSV file
        df = pd.read_csv(input_file)
        print(f"Loaded data with {len(df)} rows and {len(df.columns)} columns")
        
        # Check if CERT_ID column exists
        if 'CERT_ID' not in df.columns:
            raise ValueError("CERT_ID column not found in the CSV file")
        
        # Find skill columns (SKILL_01, SKILL_02, etc.)
        skill_columns = [col for col in df.columns if col.startswith('SKILL_')]
        
        if not skill_columns:
            raise ValueError("No skill columns found (expected columns starting with 'SKILL_')")
        
        print(f"Found {len(skill_columns)} skill columns: {skill_columns[:5]}{'...' if len(skill_columns) > 5 else ''}")
        
        # Create list to store the transformed data
        transformed_data = []
        
        # Process each row
        for index, row in df.iterrows():
            cert_id = row['CERT_ID']
            
            # Format cert_id to ensure 4-digit format with leading zeros
            try:
                # Convert to integer first (handles cases where it might be stored as text)
                cert_id_int = int(cert_id)
                # Format with leading zeros to 4 digits
                formatted_cert_id = f"{cert_id_int:04d}"
            except (ValueError, TypeError):
                # If conversion fails, keep original format
                formatted_cert_id = str(cert_id)
            
            # Go through each skill column
            for skill_col in skill_columns:
                skill_value = row[skill_col]
                
                # Only add non-empty, non-null skills
                if pd.notna(skill_value) and str(skill_value).strip() != '':
                    transformed_data.append({
                        'cert_id': formatted_cert_id,
                        'skill_name': str(skill_value).strip()
                    })
        
        # Create new DataFrame
        result_df = pd.DataFrame(transformed_data)
        
        print(f"Transformed data: {len(result_df)} skill entries from {len(df)} certificates")
        
        # Generate output filename if not provided
        if output_file is None:
            if input_file.endswith('.csv'):
                output_file = input_file.replace('.csv', '_transformed.csv')
            else:
                output_file = input_file + '_transformed.csv'
        
        # Save to CSV
        result_df.to_csv(output_file, index=False)
        print(f"Results saved to: {output_file}")
        
        # Display sample of results
        print("\nSample of transformed data:")
        print(result_df.head(10).to_string(index=False))
        
        return result_df
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found.")
        return None
    except Exception as e:
        print(f"Error processing file: {str(e)}")
        return None

def main():
    """
    Main function to run the script from command line or interactively.
    """
    
    # Check if filename provided as command line argument
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        # Interactive mode
        input_file = input("Enter the path to your CSV file: ").strip()
        output_file = input("Enter output filename (press Enter for auto-generated name): ").strip()
        if not output_file:
            output_file = None
    
    # Process the file
    result = transpose_skills(input_file, output_file)
    
    if result is not None:
        print(f"\nSuccess! Processed {len(result)} skill entries.")
    else:
        print("Processing failed. Please check your file and try again.")

if __name__ == "__main__":
    main()