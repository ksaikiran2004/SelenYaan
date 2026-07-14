import rasterio
import numpy as np
import os

def load_raster(file_path):
    """Loads a GeoTIFF and returns the 2D pixel array."""
    if not os.path.exists(file_path):
        print(f"⚠️ Warning: Cannot find {file_path}. Waiting for data download...")
        return None
    
    with rasterio.open(file_path) as dataset:
        # Read the first band of the satellite image into a NumPy array
        array_2d = dataset.read(1)
        print(f"✅ Successfully loaded: {os.path.basename(file_path)} (Shape: {array_2d.shape})")
        return array_2d

def calculate_slope(dem_array, resolution_meters=100):
    """
    Calculates the surface slope in degrees from an elevation map.
    This is the core math for our Lunar Safety Score (LSS).
    """
    if dem_array is None:
        return None
        
    print("⚙️ Calculating slope gradients...")
    # Calculate the change in elevation (z) across the x and y axes
    dz_dy, dz_dx = np.gradient(dem_array, resolution_meters)
    
    # Calculate the slope angle in radians, then convert to degrees
    slope_radians = np.arctan(np.sqrt(dz_dx**2 + dz_dy**2))
    slope_degrees = slope_radians * (180.0 / np.pi)
    
    print("✅ Slope calculation complete.")
    return slope_degrees

def test_pipeline():
    """Runs a quick diagnostic to ensure files are detected."""
    print("🚀 Initializing SelenYaan Data Pipeline...\n")
    
    # Define exact paths to where your teammate is dropping the files
    dem_path = "data/lola_dem.tif"
    radar_path = "data/minirf_radar.tif"
    thermal_path = "data/diviner_temp.tif"
    
    # 1. Load the Topography (DEM)
    dem_data = load_raster(dem_path)
    
    # 2. Calculate the Slope Hazards
    if dem_data is not None:
        slope_data = calculate_slope(dem_data)
        
        # Identify critical hazards (Slope > 15 degrees)
        hazards = np.sum(slope_data > 15)
        print(f"⚠️ Found {hazards} hazardous pixels (slope > 15°) in this region.")

if __name__ == "__main__":
    test_pipeline()