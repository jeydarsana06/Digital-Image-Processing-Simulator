import streamlit as st
import cv2
import numpy as np
from PIL import Image

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Digital Image Processing Simulator",
    page_icon="🖼️",
    layout="wide"
)

# =====================================================
# CUSTOM STYLING
# =====================================================

st.markdown("""
<style>
    .main-title {
        font-size: 32px;
        font-weight: 700;
        text-align: center;
        color: #4F8BF9;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        color: gray;
        font-size: 16px;
        margin-bottom: 25px;
    }

    .module-title {
        font-size: 25px;
        font-weight: 600;
        color: #4F8BF9;
    }
</style>
""", unsafe_allow_html=True)

# =====================================================
# APPLICATION HEADER
# =====================================================

st.markdown(
    '<div class="main-title">Digital Image Processing Simulator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Interactive Image Analysis and Processing Application</div>',
    unsafe_allow_html=True
)

st.divider()

# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("Navigation")

module = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Module 1 - Image Viewer",
        "Module 2 - Bits and Bytes",
        "Module 3 - Image Sampling",
        "Module 4 - Image Quantization"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Upload an image to explore all four "
    "Digital Image Processing modules."
)

# =====================================================
# IMAGE UPLOAD
# =====================================================

st.header("Upload Image")

uploaded_file = st.file_uploader(
    "Choose a JPG or PNG image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    try:
        # Read image and convert to RGB
        image = Image.open(uploaded_file).convert("RGB")

        rgb_image = np.array(image)

        # Convert RGB to grayscale
        gray_image = cv2.cvtColor(
            rgb_image,
            cv2.COLOR_RGB2GRAY
        )

        # Image dimensions
        height, width, channels = rgb_image.shape

        # Total pixels
        total_pixels = width * height

        # Memory calculations
        rgb_memory = rgb_image.nbytes
        gray_memory = gray_image.nbytes

        # =================================================
        # HOME PAGE
        # =================================================

        if module == "Home":

            st.success("Image uploaded successfully!")

            st.markdown("## Welcome to the Simulator")

            st.write(
                "This application demonstrates four fundamental "
                "Digital Image Processing operations."
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("Image Width", f"{width} px")
            col2.metric("Image Height", f"{height} px")
            col3.metric("Total Pixels", f"{total_pixels:,}")

            st.subheader("Original Image")

            st.image(
                rgb_image,
                caption="Uploaded RGB Image",
                use_container_width=True
            )

            st.subheader("Available Modules")

            st.markdown("""
            **Module 1 - Digital Image Viewer**
            - RGB image visualization
            - Grayscale conversion
            - Image dimensions
            - Individual pixel values

            **Module 2 - Bits and Bytes Analyzer**
            - Total pixel calculation
            - Bits per pixel
            - Memory in bytes and KB
            - Pixel analysis

            **Module 3 - Image Sampling**
            - Sampling factors 2, 4 and 8
            - Resolution reduction
            - Original and sampled image comparison
            - Pixel count comparison

            **Module 4 - Image Quantization**
            - 2, 4, 8 and 16 intensity levels
            - Grayscale quantization
            - Visual quality comparison
            - Intensity reduction analysis
            """)

        # =================================================
        # MODULE 1: DIGITAL IMAGE VIEWER
        # =================================================

        elif module == "Module 1 - Image Viewer":

            st.markdown(
                '<div class="module-title">Module 1: Digital Image Viewer</div>',
                unsafe_allow_html=True
            )

            st.write(
                "Visualize the original RGB image and its grayscale version."
            )

            st.success("Image loaded successfully!")

            st.subheader("Image Information")

            col1, col2, col3 = st.columns(3)

            col1.metric("Width", f"{width} pixels")
            col2.metric("Height", f"{height} pixels")
            col3.metric("Channels", channels)

            st.subheader("Image Visualization")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Original RGB Image")

                st.image(
                    rgb_image,
                    use_container_width=True
                )

            with col2:
                st.markdown("### Grayscale Image")

                st.image(
                    gray_image,
                    use_container_width=True
                )

            st.subheader("Individual Pixel Analysis")

            x = st.number_input(
                "X Coordinate (Column)",
                min_value=0,
                max_value=width - 1,
                value=0,
                key="m1_x"
            )

            y = st.number_input(
                "Y Coordinate (Row)",
                min_value=0,
                max_value=height - 1,
                value=0,
                key="m1_y"
            )

            rgb_pixel = rgb_image[int(y), int(x)]
            gray_pixel = gray_image[int(y), int(x)]

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### RGB Pixel Value")

                st.code(
                    f"Red: {rgb_pixel[0]}\n"
                    f"Green: {rgb_pixel[1]}\n"
                    f"Blue: {rgb_pixel[2]}"
                )

            with col2:
                st.markdown("### Grayscale Pixel Value")

                st.code(str(int(gray_pixel)))

        # =================================================
        # MODULE 2: BITS AND BYTES ANALYZER
        # =================================================

        elif module == "Module 2 - Bits and Bytes":

            st.markdown(
                '<div class="module-title">Module 2: Bits and Bytes Analyzer</div>',
                unsafe_allow_html=True
            )

            st.write(
                "Analyze image dimensions, pixel count, "
                "bits per pixel and memory requirements."
            )

            # Image dimensions
            st.subheader("1. Image Dimensions")

            col1, col2, col3 = st.columns(3)

            col1.metric("Width", f"{width} px")
            col2.metric("Height", f"{height} px")
            col3.metric("Total Pixels", f"{total_pixels:,}")

            # Bits per pixel
            st.subheader("2. Bits Per Pixel")

            col1, col2 = st.columns(2)

            col1.metric("RGB", "24 bits/pixel")
            col2.metric("Grayscale", "8 bits/pixel")

            # Memory analysis
            st.subheader("3. Image Memory Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### RGB Image")

                st.metric(
                    "Memory (Bytes)",
                    f"{rgb_memory:,}"
                )

                st.metric(
                    "Memory (KB)",
                    f"{rgb_memory / 1024:.2f}"
                )

                st.metric(
                    "Memory (MB)",
                    f"{rgb_memory / (1024 ** 2):.2f}"
                )

            with col2:
                st.markdown("### Grayscale Image")

                st.metric(
                    "Memory (Bytes)",
                    f"{gray_memory:,}"
                )

                st.metric(
                    "Memory (KB)",
                    f"{gray_memory / 1024:.2f}"
                )

                st.metric(
                    "Memory (MB)",
                    f"{gray_memory / (1024 ** 2):.2f}"
                )

            # Pixel analysis
            st.subheader("4. Individual Pixel Analysis")

            x = st.number_input(
                "X Coordinate (Column)",
                min_value=0,
                max_value=width - 1,
                value=0,
                key="m2_x"
            )

            y = st.number_input(
                "Y Coordinate (Row)",
                min_value=0,
                max_value=height - 1,
                value=0,
                key="m2_y"
            )

            rgb_pixel = rgb_image[int(y), int(x)]
            gray_pixel = gray_image[int(y), int(x)]

            col1, col2 = st.columns(2)

            with col1:
                st.write("RGB Pixel Value")

                st.code(
                    f"R: {rgb_pixel[0]}\n"
                    f"G: {rgb_pixel[1]}\n"
                    f"B: {rgb_pixel[2]}"
                )

            with col2:
                st.write("Grayscale Pixel Value")

                st.code(str(int(gray_pixel)))

        # =================================================
        # MODULE 3: IMAGE SAMPLING
        # =================================================

        elif module == "Module 3 - Image Sampling":

            st.markdown(
                '<div class="module-title">Module 3: Image Sampling</div>',
                unsafe_allow_html=True
            )

            st.write(
                "Reduce the spatial resolution of an image "
                "using different sampling factors."
            )

            # Sampling factor
            factor = st.selectbox(
                "Select Sampling Factor",
                [2, 4, 8]
            )

            # Perform sampling
            sampled_image = rgb_image[::factor, ::factor]

            sampled_height, sampled_width, _ = sampled_image.shape

            # Pixel calculations
            original_pixels = width * height

            sampled_pixels = (
                sampled_width * sampled_height
            )

            reduction = (
                (1 - sampled_pixels / original_pixels) * 100
            )

            # Image comparison
            st.subheader("1. Image Comparison")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Original Image")

                st.image(
                    rgb_image,
                    caption=f"{width} × {height}",
                    use_container_width=True
                )

            with col2:
                st.markdown(
                    f"### Sampled Image (Factor {factor})"
                )

                st.image(
                    sampled_image,
                    caption=f"{sampled_width} × {sampled_height}",
                    use_container_width=True
                )

            # Resolution analysis
            st.subheader("2. Resolution Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Original Dimensions",
                f"{width} × {height}"
            )

            col2.metric(
                "Sampled Dimensions",
                f"{sampled_width} × {sampled_height}"
            )

            col3.metric(
                "Sampling Factor",
                f"{factor}x"
            )

            # Pixel count
            st.subheader("3. Pixel Count Comparison")

            col1, col2 = st.columns(2)

            col1.metric(
                "Original Pixels",
                f"{original_pixels:,}"
            )

            col2.metric(
                "Sampled Pixels",
                f"{sampled_pixels:,}",
                delta=f"-{reduction:.2f}%"
            )

            st.progress(
                min(sampled_pixels / original_pixels, 1.0),
                text="Percentage of original pixels retained"
            )

            st.success(
                f"Sampling completed! Pixel count reduced "
                f"by {reduction:.2f}%."
            )

        # =================================================
        # MODULE 4: IMAGE QUANTIZATION
        # =================================================

        elif module == "Module 4 - Image Quantization":

            st.markdown(
                '<div class="module-title">Module 4: Image Quantization</div>',
                unsafe_allow_html=True
            )

            st.write(
                "Reduce grayscale intensity levels "
                "and compare the visual quality."
            )

            # Select intensity levels
            levels = st.selectbox(
                "Select Number of Intensity Levels",
                [2, 4, 8, 16],
                index=1
            )

            # Perform quantization
            quantized_index = np.round(
                (gray_image.astype(np.float32) / 255)
                * (levels - 1)
            )

            quantized_image = np.round(
                (quantized_index * 255) / (levels - 1)
            ).astype(np.uint8)

            # Count actual intensity values
            original_levels = len(
                np.unique(gray_image)
            )

            actual_levels = len(
                np.unique(quantized_image)
            )

            # Image comparison
            st.subheader("1. Image Quality Comparison")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Original Grayscale Image")

                st.image(
                    gray_image,
                    caption="Original: 256 possible intensity levels",
                    use_container_width=True
                )

            with col2:
                st.markdown(
                    f"### Quantized Image ({levels} Levels)"
                )

                st.image(
                    quantized_image,
                    caption=f"Quantized: {levels} selected levels",
                    use_container_width=True
                )

            # Intensity level analysis
            st.subheader("2. Intensity Level Analysis")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Original Possible Levels",
                "256"
            )

            col2.metric(
                "Selected Levels",
                levels
            )

            col3.metric(
                "Actual Levels Present",
                actual_levels
            )

            # Reduction calculation
            reduction = 256 - levels

            reduction_percentage = (
                reduction / 256
            ) * 100

            st.subheader("3. Quantization Analysis")

            col1, col2 = st.columns(2)

            col1.metric(
                "Intensity Levels Reduced",
                reduction
            )

            col2.metric(
                "Reduction Percentage",
                f"{reduction_percentage:.2f}%"
            )

            # Pixel comparison
            st.subheader("4. Pixel Intensity Comparison")

            xq = st.number_input(
                "X Coordinate (Column)",
                min_value=0,
                max_value=width - 1,
                value=0,
                key="m4_x"
            )

            yq = st.number_input(
                "Y Coordinate (Row)",
                min_value=0,
                max_value=height - 1,
                value=0,
                key="m4_y"
            )

            original_intensity = int(
                gray_image[int(yq), int(xq)]
            )

            quantized_intensity = int(
                quantized_image[int(yq), int(xq)]
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "Original Intensity",
                original_intensity
            )

            col2.metric(
                "Quantized Intensity",
                quantized_intensity
            )

            st.success(
                f"Quantization completed successfully "
                f"using {levels} intensity levels!"
            )

    except Exception as e:

        st.error(f"Unable to process the image: {e}")

else:

    st.info("Please upload an image to start the simulator.")

    st.markdown("""
    ### Application Modules

    1. Digital Image Viewer
    2. Bits and Bytes Analyzer
    3. Image Sampling
    4. Image Quantization

    Upload an image to explore all four modules.
    """)
    