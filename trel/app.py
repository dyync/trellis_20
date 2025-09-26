import gradio as gr
import numpy as np
from PIL import Image
import torch

# Initialize pipeline once at startup (not inside the function)
pipeline = None

def initialize_pipeline():
    global pipeline
    if pipeline is None:
        print("Loading TRELLIS pipeline...")
        pipeline = TrellisImageTo3DPipeline.from_pretrained("JeffreyXiang/TRELLIS-image-large")
        pipeline.cuda()
        # Preload rembg with a dummy image
        dummy_image = Image.new('RGB', (512, 512), color='white')
        pipeline.preprocess_image(dummy_image)
        print("Pipeline loaded successfully!")

def run_pipeline(image):
    # Initialize pipeline if not already done
    if pipeline is None:
        initialize_pipeline()
    
    # Convert numpy array to PIL Image
    if isinstance(image, np.ndarray):
        image = Image.fromarray(image)
    
    try:
        # Run the pipeline
        outputs = pipeline.run(
            image,
            formats=["gaussian", "mesh"],
            preprocess_image=True,  # Let pipeline handle preprocessing
        )
        
        # Return some meaningful output
        return f"3D generation successful! Generated Gaussian points: {len(outputs['gaussian'][0]._xyz)}"
        
    except Exception as e:
        return f"Error: {str(e)}"

app = gr.Interface(
    fn=run_pipeline, 
    inputs="image", 
    outputs="text",
    title="TRELLIS 3D Generator",
    description="Convert images to 3D models using TRELLIS"
)



if __name__ == "__main__":
    print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] @@@@ initialize_pipeline ...')
    initialize_pipeline()

    print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] @@@@ STARTT ...')

    app.launch(server_name=f'{os.getenv("TREL_IP")}', server_port=int(os.getenv("TREL_PORT")))