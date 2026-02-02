"""
Advanced Streamlit Dashboard for Fraud Detection System
Modern, visually appealing UI with interactive visualizations
"""

import streamlit as st
import pandas as pd
import numpy as np
import json
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from fraud_detection.pipeline import FraudDetectionPipeline
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="Fraud Detection System | Rwanda Mobile Money",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for enhanced styling with advanced design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
    
    /* Global styling - LIGHT THEME OVERRIDE */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    html, body {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
        background-attachment: fixed !important;
    }
    
    .main {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
        background-attachment: fixed !important;
        min-height: 100vh !important;
    }
    
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
    }
    
    [data-testid="stMainBlockContainer"] {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
    }
    
    .appViewContainer {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0a3d3d 0%, #0d5d4d 50%, #0f7d5d 100%) !important;
    }
    
    /* Animated background particles */
    .main::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 10% 20%, rgba(255, 255, 255, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 90% 80%, rgba(255, 255, 255, 0.06) 0%, transparent 50%),
            radial-gradient(circle at 50% 50%, rgba(255, 255, 255, 0.04) 0%, transparent 70%);
        pointer-events: none;
        z-index: 0;
        animation: drift 20s ease-in-out infinite;
    }
    
    @keyframes drift {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(30px, 30px); }
    }
    
    /* Main header with advanced animation */
    .main-header {
        background: linear-gradient(135deg, #0f9d7d 0%, #1db584 50%, #20b896 100%);
        padding: 3rem;
        border-radius: 25px;
        color: white;
        margin-bottom: 2.5rem;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3), 0 0 0 2px rgba(255, 255, 255, 0.2) inset;
        position: relative;
        overflow: hidden;
        animation: fadeInDown 0.8s ease-out;
        border: 2px solid rgba(255, 255, 255, 0.2);
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: 
            radial-gradient(circle at 30% 50%, rgba(255,255,255,0.15) 0%, transparent 50%),
            radial-gradient(circle at 70% 50%, rgba(255,107,107,0.1) 0%, transparent 50%);
        animation: rotate 25s linear infinite;
    }
    
    .main-header::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        animation: shimmerHeader 4s infinite;
    }
    
    @keyframes shimmerHeader {
        0% { left: -100%; }
        50%, 100% { left: 200%; }
    }
    
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
    
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }
    
    .main-header h1 {
        color: white;
        font-size: 3.5rem;
        margin: 0;
        font-weight: 900;
        position: relative;
        z-index: 1;
        text-shadow: 0 5px 15px rgba(0,0,0,0.3), 0 0 30px rgba(16, 185, 129, 0.5);
        font-family: 'Poppins', sans-serif;
        letter-spacing: -0.5px;
    }
    
    .main-header p {
        color: rgba(255,255,255,0.95);
        font-size: 1.3rem;
        margin: 0.8rem 0 0 0;
        position: relative;
        z-index: 1;
        font-weight: 400;
        text-shadow: 0 2px 8px rgba(0,0,0,0.2);
    }
    
    /* Enhanced card styling with glassmorphism */
    .metric-card {
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15), 0 0 0 2px rgba(255, 255, 255, 0.15) inset;
        border: 2px solid rgba(255, 255, 255, 0.15);
        margin-bottom: 1rem;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        animation: fadeInUp 0.6s ease-out;
    }
    
    .metric-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2), 0 0 0 2px rgba(255, 255, 255, 0.2) inset;
        background: rgba(255, 255, 255, 0.15);
    }
    
    /* Fraud and Safe cards with neon glow effects */
    .fraud-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.12) 0%, rgba(255, 255, 255, 0.08) 100%);
        color: #ff6b9d;
        padding: 3rem;
        border-radius: 25px;
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.2),
            0 0 0 2px rgba(255, 255, 255, 0.15) inset,
            0 0 80px rgba(255, 107, 157, 0.1);
        position: relative;
        overflow: hidden;
        animation: fadeInUp 0.6s ease-out, pulse 2s ease-in-out infinite;
        border: 2px solid rgba(255, 107, 157, 0.4);
    }
    
    .fraud-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 200%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(239, 68, 68, 0.2), transparent);
        animation: shimmer 3s infinite;
    }
    
    .fraud-card::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(239, 68, 68, 0.08) 0%, transparent 70%);
        animation: rotate 15s linear infinite;
    }
    
    .safe-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.12) 0%, rgba(255, 255, 255, 0.08) 100%);
        color: #26de81;
        padding: 3rem;
        border-radius: 25px;
        box-shadow: 
            0 20px 60px rgba(0, 0, 0, 0.2),
            0 0 0 2px rgba(255, 255, 255, 0.15) inset,
            0 0 80px rgba(38, 222, 129, 0.1);
        position: relative;
        overflow: hidden;
        animation: fadeInUp 0.6s ease-out;
        border: 2px solid rgba(38, 222, 129, 0.4);
    }
    
    .safe-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 200%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.2), transparent);
        animation: shimmer 3s infinite;
    }
    
    .safe-card::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(16, 185, 129, 0.08) 0%, transparent 70%);
        animation: rotate 15s linear infinite;
    }
    
    .safe-card h2, .fraud-card h2 {
        position: relative;
        z-index: 1;
    }
    
    .safe-card p, .fraud-card p {
        position: relative;
        z-index: 1;
    }
    
    /* Form styling with glassmorphism */
    .stNumberInput > div > div > input,
    .stTextInput > div > div > input {
        border-radius: 15px;
        border: 2px solid rgba(255, 255, 255, 0.2);
        padding: 0.85rem 1rem;
        transition: all 0.3s ease;
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        color: #0a3d3d;
        font-size: 1rem;
        font-weight: 500;
    }
    
    .stNumberInput > div > div > input:focus,
    .stTextInput > div > div > input:focus {
        border-color: rgba(255, 255, 255, 0.6);
        box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.15), 0 8px 25px rgba(0, 0, 0, 0.2);
        background: rgba(255, 255, 255, 1);
    }
    
    .stSelectbox > div > div > select {
        border-radius: 15px;
        border: 2px solid rgba(255, 255, 255, 0.2);
        padding: 0.85rem 1rem;
        transition: all 0.3s ease;
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        color: #0a3d3d;
        font-size: 1rem;
        font-weight: 500;
    }
    
    .stSelectbox > div > div > select:focus {
        border-color: rgba(255, 255, 255, 0.6);
        box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.15), 0 8px 25px rgba(0, 0, 0, 0.2);
        background: rgba(255, 255, 255, 1);
    }
    
    /* Input labels */
    .stNumberInput label,
    .stTextInput label,
    .stSelectbox label {
        color: white !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        text-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
    }
    
    /* Enhanced button styling with teal gradient */
    .stButton > button {
        background: linear-gradient(135deg, #0f9d7d 0%, #1db584 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 1.1rem 3rem;
        font-weight: 700;
        font-size: 1.1rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 
            0 10px 30px rgba(0, 0, 0, 0.4),
            0 0 0 2px rgba(255, 255, 255, 0.3) inset;
        position: relative;
        overflow: hidden;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-family: 'Poppins', sans-serif;
    }
    
    .stButton > button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 
            0 15px 45px rgba(0, 0, 0, 0.5),
            0 0 0 2px rgba(255, 255, 255, 0.5) inset,
            0 0 40px rgba(31, 157, 125, 0.6);
    }
    
    .stButton > button:active {
        transform: translateY(-2px) scale(1.01);
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button::after {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(255,255,255,0.3);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .stButton > button:hover::after {
        width: 300px;
        height: 300px;
    }
    
    /* Sidebar styling with dark gradient */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #064e3b 0%, #065f46 50%, #047857 100%);
        box-shadow: 4px 0 30px rgba(0,0,0,0.5), inset -1px 0 0 rgba(16, 185, 129, 0.3);
        position: relative;
        display: none !important;
    }
    
    /* Top navigation bar */
    [data-testid="stAppViewContainer"] {
        position: relative;
    }
    
    /* Custom top nav styling */
    .top-navbar {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 80px;
        background: linear-gradient(90deg, #064e3b 0%, #065f46 50%, #047857 100%);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-bottom: 2px solid rgba(16, 185, 129, 0.4);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        z-index: 999;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 2rem;
    }
    
    .navbar-brand {
        display: flex;
        align-items: center;
        gap: 1rem;
        color: white;
        font-size: 1.5rem;
        font-weight: 900;
        font-family: 'Poppins', sans-serif;
        text-decoration: none;
    }
    
    .navbar-brand-icon {
        font-size: 2.5rem;
        filter: drop-shadow(0 0 15px rgba(16, 185, 129, 0.8));
    }
    
    .navbar-nav {
        display: flex;
        gap: 2rem;
        align-items: center;
    }
    
    .navbar-item {
        color: rgba(255, 255, 255, 0.8);
        padding: 0.5rem 1rem;
        border-radius: 10px;
        transition: all 0.3s ease;
        cursor: pointer;
        font-weight: 600;
        text-decoration: none;
    }
    
    .navbar-item:hover {
        background: rgba(16, 185, 129, 0.3);
        color: white;
        transform: translateY(-2px);
    }
    
    .navbar-item.active {
        background: linear-gradient(135deg, #10b981 0%, #fbbf24 100%);
        color: white;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4);
    }
    
    .navbar-stats {
        display: flex;
        gap: 1.5rem;
        margin-left: auto;
    }
    
    .navbar-stat {
        text-align: center;
        color: rgba(255, 255, 255, 0.9);
    }
    
    .navbar-stat-value {
        font-size: 1.3rem;
        font-weight: 800;
        color: #fbbf24;
        font-family: 'Poppins', sans-serif;
    }
    
    .navbar-stat-label {
        font-size: 0.7rem;
        color: rgba(255, 255, 255, 0.7);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Main content padding for fixed navbar */
    [data-testid="stAppViewContainer"] > div {
        margin-top: 100px;
    }
    
    /* Radio button styling in sidebar */
    .stRadio > div {
        background: rgba(255, 255, 255, 0.15);
        padding: 1rem;
        border-radius: 15px;
        backdrop-filter: blur(15px);
        border: 2px solid rgba(255, 255, 255, 0.3);
    }
    
    .stRadio > div > label {
        color: white !important;
        font-weight: 600;
        padding: 0.9rem 1.2rem;
        border-radius: 12px;
        transition: all 0.3s ease;
        border: 1px solid transparent;
    }
    
    .stRadio > div > label:hover {
        background: rgba(255, 255, 255, 0.1);
        border-color: rgba(255, 255, 255, 0.3);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        transform: translateX(5px);
    }
    
    .stRadio > div > label[data-checked="true"] {
        background: rgba(255, 255, 255, 0.95);
        color: #667eea !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
        border-color: rgba(255, 255, 255, 1);
        font-weight: 800;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Enhanced metric styling with gradient text */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 900;
        background: linear-gradient(135deg, #10b981 0%, #fbbf24 50%, #059669 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-family: 'Poppins', sans-serif;
        text-shadow: 0 0 30px rgba(16, 185, 129, 0.5);
        word-wrap: break-word;
        overflow-wrap: break-word;
        white-space: normal;
        word-break: break-word;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.05rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.8);
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    
    [data-testid="stMetric"] {
        overflow: visible !important;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    div[data-testid="stMetricDelta"] {
        font-size: 0.9rem;
        font-weight: 500;
    }
    
    /* Info box styling with glassmorphism */
    .info-box {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        padding: 2rem;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 210, 255, 0.15), 0 0 0 1px rgba(255,255,255,0.1) inset;
        transition: all 0.4s ease;
    }
    
    .info-box:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 45px rgba(0, 210, 255, 0.25), 0 0 0 1px rgba(255,255,255,0.2) inset;
        background: rgba(255, 255, 255, 0.12);
    }
    
    .info-box h4 {
        background: linear-gradient(135deg, #10b981 0%, #fbbf24 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800;
        margin-bottom: 1rem;
        font-size: 1.3rem;
        font-family: 'Poppins', sans-serif;
    }
    
    .info-box ul {
        margin: 0;
        padding-left: 1.5rem;
        color: rgba(255, 255, 255, 0.9);
    }
    
    .info-box li {
        margin-bottom: 0.7rem;
        font-weight: 500;
        font-size: 0.95rem;
    }
    
    .info-box li::marker {
        color: #10b981;
    }
    
    /* Status badge */
    .status-badge {
        display: inline-block;
        padding: 0.6rem 1.2rem;
        border-radius: 25px;
        font-weight: 600;
        font-size: 0.95rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .status-safe {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        color: #155724;
    }
    
    .status-suspicious {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        color: #721c24;
    }
    
    /* Dataframe styling with glassmorphism */
    .stDataFrame {
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 8px 32px rgba(16, 185, 129, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.18);
        backdrop-filter: blur(10px);
    }
    
    div[data-testid="stDataFrame"] > div {
        background: rgba(255, 255, 255, 0.05) !important;
        border-radius: 20px;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        font-weight: 600;
        color: rgba(255, 255, 255, 0.9);
        padding: 1rem 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 210, 255, 0.1);
    }
    
    .streamlit-expanderHeader:hover {
        border-color: #10b981;
        background: rgba(255, 255, 255, 0.12);
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.2);
        transform: translateY(-2px);
    }
    
    /* File uploader styling */
    .stFileUploader {
        background: white;
        border-radius: 12px;
        border: 2px dashed #667eea;
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    .stFileUploader:hover {
        border-color: #764ba2;
        background: #f8f9fa;
    }
    
    /* Progress bar styling */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Alert styling with glassmorphism */
    .stAlert {
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        padding: 1.5rem;
        backdrop-filter: blur(15px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.2);
    }
    
    /* Success message */
    .stSuccess {
        background: rgba(255, 255, 255, 0.95);
        color: #16a34a;
        border-left: 4px solid #22c55e;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        border-radius: 10px;
    }
    
    /* Error message */
    .stError {
        background: rgba(255, 255, 255, 0.95);
        color: #dc2626;
        border-left: 4px solid #ef4444;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        border-radius: 10px;
    }
    
    /* Info message */
    .stInfo {
        background: rgba(255, 255, 255, 0.95);
        color: #2563eb;
        border-left: 4px solid #3b82f6;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        border-radius: 10px;
    }
    
    /* Warning message */
    .stWarning {
        background: rgba(255, 255, 255, 0.95);
        color: #ea580c;
        border-left: 4px solid #fb923c;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
        border-radius: 10px;
    }
    
    /* Sidebar metrics */
    section[data-testid="stSidebar"] [data-testid="stMetricValue"] {
        color: white !important;
        -webkit-text-fill-color: white !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stMetricLabel"] {
        color: rgba(255,255,255,0.9) !important;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: rgba(255, 255, 255, 0.1);
        padding: 1rem;
        border-radius: 20px;
        backdrop-filter: blur(10px);
        border: 2px solid rgba(255, 255, 255, 0.2);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 15px;
        padding: 1rem 2rem;
        background: rgba(255, 255, 255, 0.08);
        border: 2px solid transparent;
        font-weight: 700;
        color: rgba(255, 255, 255, 0.8);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        border-color: rgba(255, 255, 255, 0.4);
        background: rgba(255, 255, 255, 0.12);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.15);
        transform: translateY(-2px);
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(31, 157, 125, 0.6) !important;
        color: white !important;
        border-color: rgba(255, 255, 255, 0.4) !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2) !important;
        font-weight: 900 !important;
    }
    
    /* Spinner styling */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Code block styling */
    .stCodeBlock {
        border-radius: 12px;
        border: 2px solid #e9ecef;
        box-shadow: 0 4px 15px rgba(0,0,0,0.06);
    }
    
    /* Download button */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 1.1rem 3rem;
        font-weight: 700;
        font-size: 1.05rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4), 0 0 0 2px rgba(255, 255, 255, 0.3) inset;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stDownloadButton > button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 15px 45px rgba(0, 0, 0, 0.5), 0 0 40px rgba(240, 147, 251, 0.4);
    }
    
    /* Headings styling */
    h1, h2, h3, h4, h5, h6 {
        color: white !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 900 !important;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.4);
    }
    
    h1 {
        color: white !important;
        font-size: 2.5rem !important;
        text-shadow: 0 3px 15px rgba(0, 0, 0, 0.5);
    }
    
    h3 {
        font-size: 1.8rem !important;
        font-weight: 900 !important;
        margin-top: 2rem !important;
        margin-bottom: 1.5rem !important;
        color: white !important;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.4);
    }
    
    /* Markdown text */
    .stMarkdown {
        color: white !important;
    }
    
    p {
        color: rgba(255, 255, 255, 0.95) !important;
    }
    
    /* File uploader enhancement */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.15);
        border-radius: 20px;
        border: 2px dashed rgba(255, 255, 255, 0.4);
        padding: 2rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .stFileUploader:hover {
        border-color: rgba(255, 255, 255, 0.8);
        background: rgba(255, 255, 255, 0.25);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    }
    
    /* Progress bar enhancement */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #10b981 0%, #fbbf24 50%, #059669 100%);
        border-radius: 10px;
        box-shadow: 0 0 20px rgba(16, 185, 129, 0.5);
    }
    
    /* Spinner enhancement */
    .stSpinner > div {
        border-top-color: #10b981 !important;
        filter: drop-shadow(0 0 10px rgba(16, 185, 129, 0.5));
    }
</style>
""", unsafe_allow_html=True)


def init_session_state():
    """Initialize session state variables"""
    if 'pipeline' not in st.session_state:
        with st.spinner("🔄 Loading fraud detection pipeline..."):
            try:
                st.session_state.pipeline = FraudDetectionPipeline()
                st.session_state.pipeline_loaded = True
            except Exception as e:
                st.session_state.pipeline_loaded = False
                st.session_state.pipeline_error = str(e)
    
    if 'transaction_history' not in st.session_state:
        st.session_state.transaction_history = []
    
    if 'stats' not in st.session_state:
        st.session_state.stats = {
            'total_processed': 0,
            'safe_count': 0,
            'suspicious_count': 0,
            'avg_fraud_score': 0.0
        }


def create_fraud_gauge(fraud_score):
    """Create an enhanced gauge chart for fraud score with better styling"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = fraud_score * 100,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {
            'text': "<b>Fraud Risk Score</b>",
            'font': {'size': 24, 'color': '#495057', 'family': 'Inter'}
        },
        delta = {'reference': 60, 'increasing': {'color': "#ff6b6b"}, 'decreasing': {'color': "#51cf66"}},
        number = {'suffix': "%", 'font': {'size': 48, 'color': '#667eea', 'family': 'Inter'}},
        gauge = {
            'axis': {
                'range': [None, 100],
                'tickwidth': 2,
                'tickcolor': "#667eea",
                'tickfont': {'size': 14, 'family': 'Inter'}
            },
            'bar': {'color': "#667eea", 'thickness': 0.7},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "#e9ecef",
            'steps': [
                {'range': [0, 40], 'color': "rgba(81, 207, 102, 0.3)"},
                {'range': [40, 60], 'color': "rgba(255, 193, 7, 0.3)"},
                {'range': [60, 100], 'color': "rgba(255, 107, 107, 0.3)"}
            ],
            'threshold': {
                'line': {'color': "#ff6b6b", 'width': 5},
                'thickness': 0.8,
                'value': 60
            }
        }
    ))
    fig.update_layout(
        height=350,
        margin=dict(l=30, r=30, t=60, b=30),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'family': 'Inter', 'color': '#495057'}
    )
    return fig


def create_balance_flow_chart(transaction, result):
    """Create an enhanced balance flow visualization with better styling"""
    fig = go.Figure()
    
    # Origin account flow
    fig.add_trace(go.Scatter(
        x=['Old Balance', 'Transaction', 'New Balance'],
        y=[transaction['oldbalanceOrg'], 
           transaction['oldbalanceOrg'] - transaction['amount'],
           transaction['newbalanceOrig']],
        mode='lines+markers+text',
        name='Origin Account',
        line=dict(color='#667eea', width=4, shape='spline'),
        marker=dict(size=16, color='#667eea', line=dict(color='white', width=2)),
        text=[f"{transaction['oldbalanceOrg']:,.0f} RWF",
              f"-{transaction['amount']:,.0f} RWF",
              f"{transaction['newbalanceOrig']:,.0f} RWF"],
        textposition="top center",
        textfont=dict(size=12, family='Inter', color='#667eea'),
        hovertemplate='<b>Origin Account</b><br>Balance: %{y:,.0f} RWF<extra></extra>'
    ))
    
    # Destination account flow
    fig.add_trace(go.Scatter(
        x=['Old Balance', 'Transaction', 'New Balance'],
        y=[transaction['oldbalanceDest'],
           transaction['oldbalanceDest'] + transaction['amount'],
           transaction['newbalanceDest']],
        mode='lines+markers+text',
        name='Destination Account',
        line=dict(color='#764ba2', width=4, shape='spline'),
        marker=dict(size=16, color='#764ba2', line=dict(color='white', width=2)),
        text=[f"{transaction['oldbalanceDest']:,.0f} RWF",
              f"+{transaction['amount']:,.0f} RWF",
              f"{transaction['newbalanceDest']:,.0f} RWF"],
        textposition="top center",
        textfont=dict(size=12, family='Inter', color='#764ba2'),
        hovertemplate='<b>Destination Account</b><br>Balance: %{y:,.0f} RWF<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': "<b>💰 Balance Flow Visualization</b>",
            'font': {'size': 20, 'color': '#495057', 'family': 'Inter'},
            'x': 0.5,
            'xanchor': 'center'
        },
        xaxis_title="<b>Transaction Stage</b>",
        yaxis_title="<b>Balance Amount (RWF)</b>",
        height=450,
        hovermode='x unified',
        template='plotly_white',
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.8)",
        font={'family': 'Inter', 'color': '#495057'},
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.9)",
            bordercolor="#e9ecef",
            borderwidth=2
        ),
        xaxis=dict(
            showgrid=True,
            gridwidth=1,
            gridcolor='rgba(0,0,0,0.05)'
        ),
        yaxis=dict(
            showgrid=True,
            gridwidth=1,
            gridcolor='rgba(0,0,0,0.05)',
            tickformat=',.0f'
        )
    )
    
    return fig


def create_stats_dashboard(stats):
    """Create statistics dashboard"""
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📊 Total Processed",
            value=stats['total_processed'],
            delta=None
        )
    
    with col2:
        st.metric(
            label="✅ Safe Transactions",
            value=stats['safe_count'],
            delta=f"{stats['safe_count']/max(stats['total_processed'],1)*100:.1f}%" if stats['total_processed'] > 0 else "0%"
        )
    
    with col3:
        st.metric(
            label="⚠️ Suspicious Transactions",
            value=stats['suspicious_count'],
            delta=f"{stats['suspicious_count']/max(stats['total_processed'],1)*100:.1f}%" if stats['total_processed'] > 0 else "0%"
        )
    
    with col4:
        st.metric(
            label="📈 Avg Fraud Score",
            value=f"{stats['avg_fraud_score']:.3f}",
            delta=None
        )


def single_transaction_page(pipeline):
    """Enhanced single transaction detection page"""
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🔍 Single Transaction Analysis</h1>
        <p>Analyze individual transactions for fraud detection</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        st.markdown("### 💳 Transaction Details")
        st.markdown("---")
        
        # Transaction form in a container
        with st.container():
            col_type, col_amount = st.columns(2)
            
            with col_type:
                transaction_type = st.selectbox(
                    "Transaction Type",
                    ["PAYMENT", "TRANSFER", "CASH_OUT", "CASH_IN", "DEBIT"],
                    help="Select the type of transaction"
                )
            
            with col_amount:
                amount = st.number_input(
                    "💰 Amount (RWF)",
                    min_value=0.0,
                    value=100000.0,
                    step=1000.0,
                    format="%.2f",
                    help="Transaction amount in Rwandan Francs"
                )
            
            st.markdown("#### 🏦 Origin Account")
            col_org1, col_org2 = st.columns(2)
            with col_org1:
                oldbalanceOrg = st.number_input(
                    "Old Balance",
                    min_value=0.0,
                    value=1000000.0,
                    step=10000.0,
                    format="%.2f",
                    key="old_org"
                )
            with col_org2:
                newbalanceOrig = st.number_input(
                    "New Balance",
                    min_value=0.0,
                    value=900000.0,
                    step=10000.0,
                    format="%.2f",
                    key="new_org"
                )
            
            st.markdown("#### 🎯 Destination Account")
            col_dest1, col_dest2 = st.columns(2)
            with col_dest1:
                oldbalanceDest = st.number_input(
                    "Old Balance",
                    min_value=0.0,
                    value=500000.0,
                    step=10000.0,
                    format="%.2f",
                    key="old_dest"
                )
            with col_dest2:
                newbalanceDest = st.number_input(
                    "New Balance",
                    min_value=0.0,
                    value=600000.0,
                    step=10000.0,
                    format="%.2f",
                    key="new_dest"
                )
            
            step = st.number_input(
                "⏰ Time Step",
                min_value=1,
                value=1,
                step=1,
                help="Time step of the transaction"
            )
    
    with col2:
        st.markdown("### 🛡️ Detection Results")
        st.markdown("---")
        
        # Prepare transaction
        transaction = {
            "step": int(step),
            "type": transaction_type,
            "amount": float(amount),
            "oldbalanceOrg": float(oldbalanceOrg),
            "newbalanceOrig": float(newbalanceOrig),
            "oldbalanceDest": float(oldbalanceDest),
            "newbalanceDest": float(newbalanceDest)
        }
        
        # Detect button
        if st.button("🔍 Analyze Transaction", type="primary", use_container_width=True):
            with st.spinner("🔄 Analyzing transaction..."):
                time.sleep(0.5)  # Simulate processing
                result = pipeline.process_transaction(transaction)
                
                # Store in history
                result['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                result['transaction_data'] = transaction
                st.session_state.transaction_history.append(result)
                
                # Update stats
                st.session_state.stats['total_processed'] += 1
                if result['final_decision'] == 'SAFE':
                    st.session_state.stats['safe_count'] += 1
                else:
                    st.session_state.stats['suspicious_count'] += 1
                
                # Calculate average fraud score
                all_scores = [r['fraud_score'] for r in st.session_state.transaction_history]
                st.session_state.stats['avg_fraud_score'] = np.mean(all_scores) if all_scores else 0.0
                
                # Display result
                decision = result['final_decision']
                fraud_score = result['fraud_score']
                
                # Decision card
                if decision == "SUSPICIOUS":
                    st.markdown(f"""
                    <div class="fraud-card">
                        <h2 style="color: white; margin: 0;">⚠️ SUSPICIOUS TRANSACTION</h2>
                        <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0;">This transaction has been flagged as potentially fraudulent</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="safe-card">
                        <h2 style="color: white; margin: 0;">✅ SAFE TRANSACTION</h2>
                        <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0;">This transaction appears to be legitimate</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Fraud score gauge
                st.plotly_chart(create_fraud_gauge(fraud_score), use_container_width=True)
                
                # Metrics
                col_m1, col_m2, col_m3 = st.columns(3)
                with col_m1:
                    st.metric("Fraud Score", f"{fraud_score:.4f}")
                with col_m2:
                    # Extract rule name from the reason field
                    if result['rule_flag'] == 1:
                        reason_text = result['reason']
                        if "Balance error" in reason_text:
                            rule_status = "🚩 Balance Error"
                        elif "Large amount" in reason_text:
                            rule_status = "🚩 Large Amount"
                        else:
                            rule_status = "🚩 Flagged"
                    else:
                        rule_status = "✅ Clear"
                    st.metric("Rule Check", rule_status)
                with col_m3:
                    risk_level = "High" if fraud_score > 0.6 else "Medium" if fraud_score > 0.3 else "Low"
                    st.metric("Risk Level", risk_level)
                
                # Details
                st.markdown("### 📋 Analysis Details")
                st.info(result['reason'])
                
                # Balance errors
                if abs(result['errorBalanceOrig']) > 0.01 or abs(result['errorBalanceDest']) > 0.01:
                    st.warning(f"""
                    ⚠️ **Balance Inconsistencies Detected:**
                    - Origin Error: {result['errorBalanceOrig']:,.2f} RWF
                    - Destination Error: {result['errorBalanceDest']:,.2f} RWF
                    """)
                
                # Balance flow chart
                st.markdown("### 📊 Balance Flow Visualization")
                st.plotly_chart(create_balance_flow_chart(transaction, result), use_container_width=True)
                
                # JSON output
                with st.expander("📄 View Raw JSON Response"):
                    st.json(result)
    
    # Transaction History
    if st.session_state.transaction_history:
        st.markdown("---")
        st.markdown("### 📜 Recent Transaction History")
        
        history_df = pd.DataFrame([
            {
                'Time': r['timestamp'],
                'Type': r['transaction_data']['type'],
                'Amount': f"{r['transaction_data']['amount']:,.2f}",
                'Fraud Score': f"{r['fraud_score']:.4f}",
                'Decision': r['final_decision'],
                'Rule Flag': 'Yes' if r['rule_flag'] == 1 else 'No'
            }
            for r in st.session_state.transaction_history[-10:]
        ])
        
        st.dataframe(history_df, use_container_width=True, hide_index=True)


def batch_processing_page(pipeline):
    """Enhanced batch processing page"""
    st.markdown("""
    <div class="main-header">
        <h1>📦 Batch Transaction Processing</h1>
        <p>Process multiple transactions at once</p>
    </div>
    """, unsafe_allow_html=True)
    
    upload_option = st.radio(
        "Select Input Method",
        ["📤 Upload CSV File", "✍️ Manual Entry"],
        horizontal=True
    )
    
    st.markdown("---")
    
    if upload_option == "📤 Upload CSV File":
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=['csv'],
            help="CSV should contain columns: step, type, amount, oldbalanceOrg, newbalanceOrig, oldbalanceDest, newbalanceDest"
        )
        
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.success(f"✅ File loaded successfully! ({len(df)} transactions)")
            
            with st.expander("👀 Preview Data"):
                st.dataframe(df.head(10), use_container_width=True)
            
            if st.button("🚀 Process All Transactions", type="primary", use_container_width=True):
                process_batch(pipeline, df)
    else:
        st.markdown("### ✍️ Manual Transaction Entry")
        num_transactions = st.number_input(
            "Number of transactions",
            min_value=1,
            max_value=20,
            value=3,
            step=1
        )
        
        transactions = []
        for i in range(num_transactions):
            with st.expander(f"💳 Transaction {i+1}", expanded=(i == 0)):
                col1, col2 = st.columns(2)
                with col1:
                    step = st.number_input("Step", min_value=1, value=1, key=f"step_{i}")
                    txn_type = st.selectbox(
                        "Type",
                        ["PAYMENT", "TRANSFER", "CASH_OUT", "CASH_IN", "DEBIT"],
                        key=f"type_{i}"
                    )
                    amount = st.number_input(
                        "Amount",
                        min_value=0.0,
                        value=100000.0,
                        key=f"amount_{i}"
                    )
                
                with col2:
                    oldbalanceOrg = st.number_input(
                        "Old Balance (Origin)",
                        min_value=0.0,
                        value=1000000.0,
                        key=f"old_org_{i}"
                    )
                    newbalanceOrig = st.number_input(
                        "New Balance (Origin)",
                        min_value=0.0,
                        value=900000.0,
                        key=f"new_org_{i}"
                    )
                    oldbalanceDest = st.number_input(
                        "Old Balance (Dest)",
                        min_value=0.0,
                        value=500000.0,
                        key=f"old_dest_{i}"
                    )
                    newbalanceDest = st.number_input(
                        "New Balance (Dest)",
                        min_value=0.0,
                        value=600000.0,
                        key=f"new_dest_{i}"
                    )
                
                transactions.append({
                    "step": int(step),
                    "type": txn_type,
                    "amount": float(amount),
                    "oldbalanceOrg": float(oldbalanceOrg),
                    "newbalanceOrig": float(newbalanceOrig),
                    "oldbalanceDest": float(oldbalanceDest),
                    "newbalanceDest": float(newbalanceDest)
                })
        
        if st.button("🚀 Process Transactions", type="primary", use_container_width=True):
            df = pd.DataFrame(transactions)
            process_batch(pipeline, df)


def process_batch(pipeline, df):
    """Enhanced batch processing with visualizations"""
    results = []
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for idx, row in df.iterrows():
        try:
            transaction = row.to_dict()
            result = pipeline.process_transaction(transaction)
            result['transaction_id'] = idx
            result['transaction_data'] = transaction
            results.append(result)
            status_text.text(f"Processing transaction {idx + 1}/{len(df)}...")
        except Exception as e:
            st.error(f"❌ Error processing transaction {idx}: {e}")
        
        progress_bar.progress((idx + 1) / len(df))
    
    status_text.empty()
    progress_bar.empty()
    
    # Results DataFrame
    results_df = pd.DataFrame(results)
    
    # Summary metrics
    safe_count = (results_df['final_decision'] == 'SAFE').sum()
    suspicious_count = (results_df['final_decision'] == 'SUSPICIOUS').sum()
    avg_fraud_score = results_df['fraud_score'].mean()
    
    st.markdown("### 📊 Processing Summary")
    create_stats_dashboard({
        'total_processed': len(results_df),
        'safe_count': safe_count,
        'suspicious_count': suspicious_count,
        'avg_fraud_score': avg_fraud_score
    })
    
    # Visualizations
    col_v1, col_v2 = st.columns(2)
    
    with col_v1:
        # Enhanced Decision distribution pie chart
        decision_counts = results_df['final_decision'].value_counts()
        fig_pie = px.pie(
            values=decision_counts.values,
            names=decision_counts.index,
            title="<b>📊 Transaction Decision Distribution</b>",
            color_discrete_map={'SAFE': '#51cf66', 'SUSPICIOUS': '#ff6b6b'},
            hole=0.4
        )
        fig_pie.update_traces(
            textposition='inside',
            textinfo='percent+label',
            textfont_size=14,
            marker=dict(line=dict(color='white', width=3))
        )
        fig_pie.update_layout(
            font={'family': 'Inter', 'size': 14, 'color': '#495057'},
            title={'font': {'size': 18}},
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            )
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col_v2:
        # Enhanced Fraud score distribution
        fig_hist = px.histogram(
            results_df,
            x='fraud_score',
            nbins=25,
            title="<b>📈 Fraud Score Distribution</b>",
            color='final_decision',
            color_discrete_map={'SAFE': '#51cf66', 'SUSPICIOUS': '#ff6b6b'},
            labels={'fraud_score': 'Fraud Score', 'count': 'Count'}
        )
        fig_hist.update_layout(
            bargap=0.1,
            font={'family': 'Inter', 'size': 12, 'color': '#495057'},
            title={'font': {'size': 18}},
            xaxis_title="<b>Fraud Score</b>",
            yaxis_title="<b>Transaction Count</b>",
            plot_bgcolor="rgba(255,255,255,0.8)",
            paper_bgcolor="rgba(0,0,0,0)",
            showlegend=True,
            legend=dict(title="Decision")
        )
        st.plotly_chart(fig_hist, use_container_width=True)
    
    # Additional visualizations
    st.markdown("### 📊 Additional Insights")
    
    col_v3, col_v4 = st.columns(2)
    
    with col_v3:
        # Transaction amounts by decision
        fig_box = px.box(
            results_df,
            x='final_decision',
            y=results_df['transaction_data'].apply(lambda x: x['amount']),
            color='final_decision',
            title="<b>💰 Transaction Amounts by Decision</b>",
            color_discrete_map={'SAFE': '#51cf66', 'SUSPICIOUS': '#ff6b6b'},
            labels={'x': 'Decision', 'y': 'Amount (RWF)'}
        )
        fig_box.update_layout(
            font={'family': 'Inter', 'size': 12, 'color': '#495057'},
            title={'font': {'size': 18}},
            yaxis_title="<b>Amount (RWF)</b>",
            xaxis_title="<b>Decision</b>",
            plot_bgcolor="rgba(255,255,255,0.8)",
            paper_bgcolor="rgba(0,0,0,0)",
            showlegend=False
        )
        st.plotly_chart(fig_box, use_container_width=True)
    
    with col_v4:
        # Transaction type distribution
        type_counts = results_df['transaction_data'].apply(lambda x: x['type']).value_counts()
        fig_bar = px.bar(
            x=type_counts.index,
            y=type_counts.values,
            title="<b>📋 Transaction Types Distribution</b>",
            labels={'x': 'Transaction Type', 'y': 'Count'},
            color=type_counts.values,
            color_continuous_scale=['#667eea', '#764ba2']
        )
        fig_bar.update_layout(
            font={'family': 'Inter', 'size': 12, 'color': '#495057'},
            title={'font': {'size': 18}},
            xaxis_title="<b>Transaction Type</b>",
            yaxis_title="<b>Count</b>",
            plot_bgcolor="rgba(255,255,255,0.8)",
            paper_bgcolor="rgba(0,0,0,0)",
            showcolorbar=False
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Detailed results table
    st.markdown("### 📋 Detailed Results")
    
    # Enhanced results table
    display_df = results_df.copy()
    display_df['Amount'] = display_df['transaction_data'].apply(lambda x: f"{x['amount']:,.2f}")
    display_df['Type'] = display_df['transaction_data'].apply(lambda x: x['type'])
    display_df = display_df[['Type', 'Amount', 'fraud_score', 'rule_flag', 'final_decision', 'reason']]
    display_df.columns = ['Type', 'Amount (RWF)', 'Fraud Score', 'Rule Flag', 'Decision', 'Reason']
    display_df['Rule Flag'] = display_df['Rule Flag'].map({1: '🚩 Flagged', 0: '✅ Clear'})
    display_df['Decision'] = display_df['Decision'].apply(
        lambda x: f"✅ {x}" if x == 'SAFE' else f"⚠️ {x}"
    )
    
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    
    # Download button
    csv = results_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Results as CSV",
        data=csv,
        file_name=f"fraud_detection_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv",
        use_container_width=True
    )


def system_info_page(pipeline):
    """Enhanced system information page"""
    st.markdown("""
    <div class="main-header">
        <h1>ℹ️ System Information</h1>
        <p>Learn about the fraud detection system architecture and capabilities</p>
    </div>
    """, unsafe_allow_html=True)
    
    # System status
    st.markdown("### 🟢 System Status")
    col_status1, col_status2 = st.columns(2)
    
    with col_status1:
        st.success(f"✅ Pipeline Status: {'Ready' if pipeline.is_trained else 'Not Ready'}")
        st.info(f"🤖 Model Type: Random Forest Classifier")
        st.info(f"📊 Threshold: {pipeline.ml_model.threshold}")
    
    with col_status2:
        st.info(f"📈 Total Processed: {st.session_state.stats['total_processed']}")
        st.info(f"✅ Safe: {st.session_state.stats['safe_count']}")
        st.info(f"⚠️ Suspicious: {st.session_state.stats['suspicious_count']}")
    
    # Architecture
    st.markdown("### 🏗️ System Architecture")
    
    col_arch1, col_arch2, col_arch3 = st.columns(3)
    
    with col_arch1:
        st.markdown("""
        <div class="info-box">
            <h4>🔍 Rule-Based Detection</h4>
            <ul>
                <li>Balance error detection</li>
                <li>Large amount flagging</li>
                <li>Fast execution</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col_arch2:
        st.markdown("""
        <div class="info-box">
            <h4>🤖 Machine Learning</h4>
            <ul>
                <li>Random Forest model</li>
                <li>7 feature inputs</li>
                <li>Probability scoring</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col_arch3:
        st.markdown("""
        <div class="info-box">
            <h4>⚖️ Decision Layer</h4>
            <ul>
                <li>Combines rules & ML</li>
                <li>Threshold-based</li>
                <li>Detailed explanations</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Features
    st.markdown("### 📋 Model Features")
    features_df = pd.DataFrame({
        '🔢 Feature': ['Step', 'Type', 'Amount', 'Balance Orig Ratio', 'Balance Dest Ratio', 'Error Balance Orig', 'Error Balance Dest'],
        '📝 Description': [
            'Time step of transaction',
            'Transaction type (encoded)',
            'Transaction amount',
            'New/old balance ratio (origin)',
            'New/old balance ratio (destination)',
            'Balance calculation error (origin)',
            'Balance calculation error (destination)'
        ],
        '📊 Importance': ['Medium', 'High', 'Very High', 'High', 'High', 'Very High', 'Very High']
    })
    st.dataframe(
        features_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            '📊 Importance': st.column_config.TextColumn(
                '📊 Importance',
                help="Feature importance level"
            )
        }
    )
    
    # API Usage
    st.markdown("### 💻 API Usage Example")
    st.code("""
from fraud_detection.pipeline import FraudDetectionPipeline

# Initialize pipeline
pipeline = FraudDetectionPipeline()

# Process transaction
transaction = {
    "step": 1,
    "type": "TRANSFER",
    "amount": 1000000,
    "oldbalanceOrg": 5000000,
    "newbalanceOrig": 4000000,
    "oldbalanceDest": 1000000,
    "newbalanceDest": 2000000
}

result = pipeline.process_transaction(transaction)
print(result)
    """, language="python")


def main():
    """Main application with top navigation"""
    # Initialize session state
    init_session_state()
    
    # Check if pipeline is loaded
    if not st.session_state.pipeline_loaded:
        st.error(f"❌ Error loading pipeline: {st.session_state.pipeline_error}")
        st.info("Please run 'py train_model.py' first to train the model.")
        st.stop()
    
    pipeline = st.session_state.pipeline
    stats = st.session_state.stats
    
    # Top Navigation Bar
    nav_html = f"""
    <style>
        /* Fixed top navbar */
        .top-nav-container {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 999;
            background: linear-gradient(90deg, #064e3b 0%, #065f46 50%, #047857 100%);
            backdrop-filter: blur(20px);
            border-bottom: 2px solid rgba(16, 185, 129, 0.4);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
            padding: 1rem 2rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            height: 80px;
        }}
        
        .nav-brand {{
            display: flex;
            align-items: center;
            gap: 1rem;
            color: white;
            text-decoration: none;
            flex-shrink: 0;
        }}
        
        .nav-brand-icon {{
            font-size: 2.5rem;
            filter: drop-shadow(0 0 15px rgba(16, 185, 129, 0.8));
        }}
        
        .nav-brand-text {{
            font-size: 1.5rem;
            font-weight: 900;
            font-family: 'Poppins', sans-serif;
            text-shadow: 0 0 20px rgba(16, 185, 129, 0.5);
        }}
        
        .nav-center {{
            display: flex;
            gap: 1rem;
            flex: 1;
            justify-content: center;
            margin: 0 2rem;
        }}
        
        .nav-stats {{
            display: flex;
            gap: 2rem;
            flex-shrink: 0;
        }}
        
        .nav-stat {{
            text-align: center;
        }}
        
        .nav-stat-value {{
            font-size: 1.3rem;
            font-weight: 800;
            color: #fbbf24;
            font-family: 'Poppins', sans-serif;
        }}
        
        .nav-stat-label {{
            font-size: 0.7rem;
            color: rgba(255, 255, 255, 0.7);
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        /* Adjust main content for top nav */
        .block-container {{
            padding-top: 120px !important;
        }}
    </style>
    
    <div class="top-nav-container">
        <div class="nav-brand">
            <span class="nav-brand-icon">🛡️</span>
            <span class="nav-brand-text">Fraud Detection</span>
        </div>
        <div class="nav-stats">
            <div class="nav-stat">
                <div class="nav-stat-value">{stats['total_processed']}</div>
                <div class="nav-stat-label">Total</div>
            </div>
            <div class="nav-stat">
                <div class="nav-stat-value" style="color: #10b981;">✅</div>
                <div class="nav-stat-label">Safe</div>
            </div>
            <div class="nav-stat">
                <div class="nav-stat-value" style="color: #ff6b6b;">⚠️</div>
                <div class="nav-stat-label">Alert</div>
            </div>
        </div>
    </div>
    """
    st.markdown(nav_html, unsafe_allow_html=True)
    
    # Page selector using tabs
    st.markdown("### Navigation")
    tab1, tab2, tab3 = st.tabs(["🔍 Single Transaction", "📦 Batch Processing", "ℹ️ System Info"])
    
    with tab1:
        single_transaction_page(pipeline)
    
    with tab2:
        batch_processing_page(pipeline)
    
    with tab3:
        system_info_page(pipeline)
    
    # Footer with clear history
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🗑️ Clear All History", use_container_width=True):
            st.session_state.transaction_history = []
            st.session_state.stats = {
                'total_processed': 0,
                'safe_count': 0,
                'suspicious_count': 0,
                'avg_fraud_score': 0.0
            }
            st.rerun()


if __name__ == '__main__':
    main()
