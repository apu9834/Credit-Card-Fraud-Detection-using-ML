import streamlit as st
import pickle
import numpy as np

# Configure page
st.set_page_config(
    page_title="Credit Card Transaction Fraud Detection",
    page_icon="🏦"
)

# Load models
@st.cache_resource
def load_models():
    """Load the trained fraud detection model and scaler"""
    try:
        with open('model_final.pkl', 'rb') as file:
            model = pickle.load(file)
        
        with open('scaler.pkl', 'rb') as file:
            scaler = pickle.load(file)
        
        return model, scaler
    except FileNotFoundError:
        st.error("Model files not found. Please ensure 'fraud_model.pkl' and 'fraud_scaler.pkl' are in the same directory.")
        return None, None
    except Exception as e:
        st.error(f"Error loading models: {e}")
        return None, None

def parse_input_values(input_text):
    """Parse comma-separated values from text input"""
    try:
        # Remove brackets if present
        input_text = input_text.strip().strip('[]')
        
        # Split by comma and convert to float
        values = [float(x.strip()) for x in input_text.split(',')]
        
        if len(values) != 29:
            st.error(f"Expected 29 values, but got {len(values)}. Please provide all 29 features (V1-V28 + Amount).")
            return None
            
        return values
    except ValueError as e:
        st.error(f"Error parsing values: {e}. Please ensure all values are numbers separated by commas.")
        return None

def predict_fraud(features, model, scaler):
    """Make fraud prediction"""
    try:
        # Convert to numpy array
        features_array = np.array(features).reshape(1, -1)
        
        # Scale features
        features_scaled = scaler.transform(features_array)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        
        # Get probability if available
        try:
            probability = model.predict_proba(features_scaled)[0]
            fraud_prob = probability[1]  # Probability of fraud (class 1)
        except:
            fraud_prob = float(prediction)
        
        return {
            'prediction': prediction,
            'fraud_probability': fraud_prob
        }
    except Exception as e:
        st.error(f"Error making prediction: {e}")
        return None

def main():
    st.title("🏦 Credit Card Transaction Fraud Detection")
    st.write("Enter all 29 feature values (V1-V28 + Amount) separated by commas:")
    
    # Load models
    model, scaler = load_models()
    
    if model is None or scaler is None:
        st.stop()
    
    # Input section
    st.subheader("Feature Values")
    st.write("**Format:** V1, V2, V3, ..., V28, Amount")
    
    # Text area for input
    feature_input = st.text_area(
        "Enter values:",
        placeholder="1.0, -2.5, 0.8, 1.2, -0.3, 0.5, -1.1, 0.2, 0.9, -0.7, 1.3, -0.4, 0.6, -0.8, 1.1, -0.2, 0.3, -0.9, 0.7, -1.4, 0.1, -0.5, 1.6, -0.6, 0.4, -1.0, 0.8, -0.3, 149.62",
        height=100
    )
    
    # Submit button
    if st.button("Detect Fraud", type="primary"):
        if feature_input:
            features = parse_input_values(feature_input)
            if features:
                result = predict_fraud(features, model, scaler)
                
                if result is not None:
                    # Display result
                    st.subheader("Detection Result")
                    
                    if result['prediction'] == 1:
                        st.error("🚨 FRAUD DETECTED!")
                        st.write(f"**Fraud Probability:** {result['fraud_probability']:.2%}")
                        st.write("**Recommendation:** This transaction appears to be fraudulent.")
                    else:
                        st.success("✅ NORMAL TRANSACTION")
                        st.write(f"**Fraud Probability:** {result['fraud_probability']:.2%}")
                        st.write("**Recommendation:** This transaction appears to be legitimate.")
        else:
            st.error("Please enter the feature values.")

if __name__ == "__main__":
    main()