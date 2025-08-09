import streamlit as st
import qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H
import io
from PIL import Image

def create_qr_code(data, error_correction, fill_color, back_color, box_size, border):
    """Generate QR code with given parameters"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=error_correction,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    qr_image = qr.make_image(fill_color=fill_color, back_color=back_color)
    return qr_image

def main():
    st.set_page_config(page_title="QR Code Generator", page_icon="🔗")
    
    # Add CSS for better styling
    st.markdown("""
        <style>
        .main {
            padding: 2rem;
        }
        .stTitle {
            color: #2c3e50;
            font-size: 2.5rem;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("🔗 QR Code Generator")
    
    # Create tabs for different input types
    tab1, tab2 = st.tabs(["URL QR Code", "Text QR Code"])
    
    with tab1:
        url = st.text_input("Enter a URL to generate its QR code:", 
                           placeholder="https://www.example.com")
        data = url if url else None
        
    with tab2:
        text = st.text_area("Enter text to generate its QR code:", 
                           placeholder="Enter your text here...")
        if text:
            data = text
    
    # QR Code customization options
    st.sidebar.header("Customize Your QR Code")
    
    error_correction_options = {
        "Low (7%)": ERROR_CORRECT_L,
        "Medium (15%)": ERROR_CORRECT_M,
        "Quarter (25%)": ERROR_CORRECT_Q,
        "High (30%)": ERROR_CORRECT_H
    }
    error_correction = st.sidebar.selectbox(
        "Error Correction Level",
        list(error_correction_options.keys())
    )
    
    fill_color = st.sidebar.color_picker("QR Code Color", "#000000")
    back_color = st.sidebar.color_picker("Background Color", "#FFFFFF")
    
    box_size = st.sidebar.slider("QR Code Size", 5, 20, 10)
    border = st.sidebar.slider("Border Size", 1, 5, 4)
    
    if data:
        try:
            # Generate QR code
            qr_image = create_qr_code(
                data,
                error_correction_options[error_correction],
                fill_color,
                back_color,
                box_size,
                border
            )
            
            # Convert to bytes
            buf = io.BytesIO()
            qr_image.save(buf, format="PNG")
            byte_im = buf.getvalue()
            
            # Display QR code
            col1, col2, col3 = st.columns([1,2,1])
            with col2:
                st.image(byte_im, caption="Scan this QR code", use_container_width=True)
                
                st.download_button(
                    label="⬇️ Download QR Code",
                    data=byte_im,
                    file_name="qr_code.png",
                    mime="image/png",
                )
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
    else:
        st.info("Please enter a URL or text above to generate a QR code.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center'>
            <p>Made with ❤️ using Streamlit and qrcode</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
    