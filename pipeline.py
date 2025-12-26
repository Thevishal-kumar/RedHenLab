import argparse
import os
import sys
import warnings

# Suppress warnings to keep logs clean
warnings.filterwarnings("ignore")

def process_video(input_file, model_size="base"):
    """
    Main pipeline function to transcribe video files.
    """
    print(f"\n--- [Red Hen Lab] Multimodal Pipeline Started ---")
    print(f"Target File: {input_file}")
    
    # 1. Validation: Check if file exists
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        sys.exit(1)

    try:
        # 2. Import Whisper (Lazy import to speed up initial checks)
        print(" [1/3] Loading OpenAI Whisper Model...")
        import whisper
        model = whisper.load_model(model_size)

        # 3. Transcribe
        print(" [2/3] Transcribing Audio (this may take time)...")
        # Whisper handles audio extraction automatically via ffmpeg
        result = model.transcribe(input_file)
        
        # 4. Save Output
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}_transcript.txt"
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result["text"])
        
        print(f" [3/3] Success! Transcript saved to: {output_file}")
        print("--- Pipeline Finished ---\n")

    except Exception as e:
        print(f"\nCRITICAL ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # Setup Command Line Arguments (Required for HPC usage)
    parser = argparse.ArgumentParser(description='Red Hen Lab Audio Pipeline')
    parser.add_argument('input_file', help='Path to the video/audio file to process')
    parser.add_argument('--model', default='base', help='Whisper model size (tiny, base, small, medium, large)')
    
    args = parser.parse_args()
    
    process_video(args.input_file, args.model)