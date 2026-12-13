import streamlit as st
from pathlib import Path
import base64
import urllib.parse

st.set_page_config(
    page_title="Nageswari AI Services | Creative AI & Automation",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

# IMPORTANT: Replace this with your WhatsApp number including country code.
# Example format for India: 919876543210 (do not include + or spaces).
WHATSAPP_NUMBER = "91XXXXXXXXXX"

def img_b64(filename):
    path = ASSETS / filename
    if not path.exists():
        return ""
    return base64.b64encode(path.read_bytes()).decode("utf-8")

def wa_link(message="Hi Nageswari, I would like to know more about your AI services."):
    number = WHATSAPP_NUMBER.strip().replace("+", "").replace(" ", "")
    if "X" in number or not number:
        return "#contact"
    return f"https://wa.me/{number}?text={urllib.parse.quote(message)}"

def image_html(filename, alt="", cls=""):
    data = img_b64(filename)
    if not data:
        return ""
    return f'<img class="{cls}" src="data:image/jpeg;base64,{data}" alt="{alt}">'

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');
:root { --navy:#07172f; --navy2:#0d2345; --gold:#e9b94f; --cyan:#25c7e8; --ink:#17243a; --muted:#64748b; }
html { scroll-behavior:smooth; }
.stApp { background:#f6f8fc; color:var(--ink); font-family:'DM Sans',sans-serif; }
.block-container { max-width:1180px; padding-top:1rem; padding-bottom:3rem; }
header, footer {visibility:hidden;}
#MainMenu {visibility:hidden;}
div[data-testid="stToolbar"] {visibility:hidden;height:0;}
section[data-testid="stSidebar"] {display:none;}
.navbar {display:flex; align-items:center; justify-content:space-between; gap:18px; padding:14px 22px; border:1px solid #e6eaf1; border-radius:18px; background:rgba(255,255,255,.92); box-shadow:0 8px 28px rgba(10,28,58,.06); margin-bottom:22px;}
.brand {display:flex;align-items:center;gap:12px;font-weight:800;color:var(--navy);letter-spacing:.2px;}
.brand-mark {width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#f8d77e,#d99a22);display:flex;align-items:center;justify-content:center;color:#07172f;font-size:23px;font-weight:900;box-shadow:0 5px 14px #d7a83c55;}
.brand small {display:block;color:#9b741d;font-size:10px;letter-spacing:2px;font-weight:800;}
.navlinks a {color:#334155;text-decoration:none;font-size:13px;font-weight:700;margin-left:18px;}
.navlinks a:hover {color:#b98518;}
.hero {background:radial-gradient(circle at 78% 22%,#164a77 0,#102c50 30%,#07172f 72%);border-radius:28px;padding:44px 42px;color:white;position:relative;overflow:hidden;box-shadow:0 22px 55px rgba(5,20,45,.18);}
.hero:after {content:"";position:absolute;width:340px;height:340px;border:1px solid #e9b94f44;border-radius:50%;right:-110px;top:-150px;box-shadow:0 0 0 35px #e9b94f0d,0 0 0 75px #e9b94f08;}
.eyebrow {color:#f1c65d;font-size:12px;font-weight:800;letter-spacing:2.5px;text-transform:uppercase;margin-bottom:14px;}
.hero h1 {font-family:'Playfair Display',serif;font-size:clamp(38px,5vw,62px);line-height:1.08;margin:0 0 18px;color:#fff;}
.hero h1 span {color:#f2c85f;}
.hero p {font-size:16px;line-height:1.8;color:#d5e2f1;max-width:610px;margin-bottom:24px;}
.hero-img {width:100%;max-height:540px;object-fit:cover;border-radius:20px;border:1px solid #e9b94f88;box-shadow:0 16px 40px #0007;}
.pill {display:inline-block;padding:8px 12px;border:1px solid #ffffff33;border-radius:99px;color:#e6edf7;font-size:11px;margin:4px 5px 0 0;background:#ffffff0d;}
.cta {display:inline-block;background:linear-gradient(135deg,#f7d978,#e3a92e);color:#10203b!important;text-decoration:none;padding:13px 20px;border-radius:12px;font-weight:800;font-size:14px;box-shadow:0 8px 20px #d6a23c33;}
.cta-outline {display:inline-block;border:1px solid #ffffff66;color:#fff!important;text-decoration:none;padding:12px 18px;border-radius:12px;font-weight:700;font-size:14px;margin-left:8px;}
.section {padding:58px 0 8px;}
.kicker {color:#b78319;font-size:11px;letter-spacing:2.5px;font-weight:900;text-transform:uppercase;margin-bottom:8px;}
.section-title {font-family:'Playfair Display',serif;font-size:clamp(29px,3vw,40px);color:var(--navy);margin:0 0 10px;}
.section-sub {color:#64748b;line-height:1.75;max-width:720px;font-size:15px;}
.service-card {background:#fff;border:1px solid #e8edf4;border-radius:18px;padding:23px;height:100%;box-shadow:0 8px 26px rgba(10,28,58,.045);transition:.2s;}
.service-card:hover {transform:translateY(-4px);border-color:#e7c36f;box-shadow:0 15px 35px rgba(10,28,58,.09);}
.service-icon {width:46px;height:46px;border-radius:14px;background:#fff6df;display:flex;align-items:center;justify-content:center;font-size:23px;margin-bottom:15px;}
.service-card h3 {font-size:17px;color:var(--navy);margin:0 0 8px;}
.service-card p {font-size:13px;color:#64748b;line-height:1.7;margin:0;}
.tag {display:inline-block;margin-top:13px;color:#9a6c0c;background:#fff8e8;border-radius:99px;padding:5px 9px;font-size:10px;font-weight:800;}
.band {background:linear-gradient(110deg,#0a1b36,#12385d);border-radius:24px;padding:30px;color:white;}
.band h2 {font-family:'Playfair Display',serif;color:white;font-size:30px;margin:0 0 10px;}
.band p {color:#d5e2f1;line-height:1.75;font-size:14px;}
.stat {border-left:2px solid #e9b94f;padding-left:13px;margin:10px 0;}
.stat b {display:block;color:#f2c85f;font-size:20px;}
.stat span {color:#cbd5e1;font-size:11px;}
.portfolio-img {width:100%;height:270px;object-fit:cover;border-radius:16px;border:1px solid #e6eaf1;}
.about-img {width:100%;max-height:490px;object-fit:cover;border-radius:22px;box-shadow:0 16px 38px #0b1d3830;}
.quote {background:#fff;border-left:4px solid #e7b746;padding:17px 20px;border-radius:0 14px 14px 0;color:#334155;line-height:1.7;font-size:14px;}
.contact {background:#07172f;border-radius:26px;padding:36px;color:white;}
.contact h2 {font-family:'Playfair Display',serif;color:white;font-size:34px;margin:0 0 12px;}
.contact p {color:#cfdaea;line-height:1.75;}
.contact a {text-decoration:none;}
.footer {text-align:center;color:#718096;font-size:12px;padding:28px 0 5px;}
hr {border:none;border-top:1px solid #e5eaf2;margin:24px 0;}
@media(max-width:760px){.hero{padding:28px 22px}.navbar{padding:12px 15px}.navlinks{display:none}.cta-outline{margin:10px 0 0 0}.section{padding-top:42px}}
</style>
""", unsafe_allow_html=True)

# Navigation
st.markdown("""
<div class="navbar">
  <div class="brand"><div class="brand-mark">N</div><div>NAGESWARI <small>AI SERVICES</small></div></div>
  <div class="navlinks">
    <a href="#services">SERVICES</a><a href="#portfolio">PORTFOLIO</a><a href="#about">ABOUT</a><a href="#contact">CONTACT</a>
  </div>
</div>
""", unsafe_allow_html=True)

# Hero
c1, c2 = st.columns([1.08, .92], gap="large")
with c1:
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">Creative AI • Digital Solutions • Smart Growth</div>
      <h1>Ideas into <span>Impact.</span><br>Powered by AI.</h1>
      <p>Creative designs, engaging AI videos, professional websites and intelligent automations — thoughtfully crafted to help your business build a stronger digital presence.</p>
      <a class="cta" href="#contact">Let's Work Together ↗</a>
      <a class="cta-outline" href="#services">Explore Services</a>
      <div style="margin-top:22px">
        <span class="pill">AI Poster Design</span><span class="pill">AI Video Creation</span>
        <span class="pill">Web Design</span><span class="pill">Workflow Automation</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown(image_html("ai_services_poster.jpg", "Nageswari AI services and AI agents poster", "hero-img"), unsafe_allow_html=True)

# Services
st.markdown('<div class="section" id="services"><div class="kicker">What I can do for your business</div><h2 class="section-title">AI services designed to move you forward.</h2><p class="section-sub">From eye-catching creative content to practical digital systems, get the support you need to present your brand professionally, connect with customers and save time.</p></div>', unsafe_allow_html=True)

services = [
    ("🎨","AI Poster & Graphic Design","Promotional posters, festival creatives, product ads, social media posts, thumbnails and brand-focused visual designs.","For brands & creators"),
    ("🎬","AI Video Creation","AI-generated promotional videos, reels, product explainers, talking-avatar concepts and short-form social content.","For social media"),
    ("💻","Website Design & Landing Pages","Modern, responsive business websites and single-page landing pages that clearly present your services and encourage enquiries.","For businesses"),
    ("⚙️","Business Automation","Workflow automation for repetitive tasks, enquiry handling, follow-ups, reminders and simple business processes.","Save time"),
    ("🤖","AI Agents & Assistants","Practical AI-agent workflows such as follow-up agents, reminder agents and customer enquiry support.","Work smarter"),
    ("📱","Social Media Content Support","Content ideas, captions, campaign creatives and visual assets to keep your online presence consistent.","Build visibility"),
]
cols = st.columns(3, gap="medium")
for i, (icon, title, desc, tag) in enumerate(services):
    with cols[i % 3]:
        st.markdown(f'<div class="service-card"><div class="service-icon">{icon}</div><h3>{title}</h3><p>{desc}</p><span class="tag">{tag}</span></div>', unsafe_allow_html=True)
    if i in (2,):
        pass

# Process band
st.markdown('<div style="height:26px"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="band">
  <div class="kicker">Simple process • Clear communication</div>
  <h2>From your idea to a finished digital solution.</h2>
  <p>Every project starts with understanding your goal. We discuss what you need, agree on the direction, create the solution and refine it with your feedback.</p>
</div>
""", unsafe_allow_html=True)
p1,p2,p3 = st.columns(3)
for col, n, title, desc in [
    (p1,"01","Share your idea","Tell me about your business, audience and the result you want."),
    (p2,"02","Plan & create","Choose the right creative or automation solution for your requirement."),
    (p3,"03","Review & deliver","Review the work, share feedback and receive the final deliverable."),
]:
    with col:
        st.markdown(f'<div class="service-card" style="margin-top:14px"><div class="kicker">{n}</div><h3>{title}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

# Portfolio
st.markdown('<div class="section" id="portfolio"><div class="kicker">Selected visual samples</div><h2 class="section-title">A glimpse of creativity.</h2><p class="section-sub">A few visual examples from the images shared for this website. Your portfolio can grow as you add more completed client projects.</p></div>', unsafe_allow_html=True)
g1,g2,g3 = st.columns(3, gap="medium")
with g1:
    st.markdown(image_html("ai_services_poster.jpg","AI services promotional poster","portfolio-img"), unsafe_allow_html=True)
    st.caption("AI services & automation creative")
with g2:
    st.markdown(image_html("brand_artwork.jpg","Nageswari AI Creations brand artwork","portfolio-img"), unsafe_allow_html=True)
    st.caption("Brand identity & creator artwork")
with g3:
    st.markdown(image_html("founder_gallery.jpg","Nageswari portrait gallery","portfolio-img"), unsafe_allow_html=True)
    st.caption("Creative portrait presentation")

# About
st.markdown('<div class="section" id="about"><div class="kicker">Meet your creative partner</div><h2 class="section-title">A personal touch. A smarter digital approach.</h2></div>', unsafe_allow_html=True)
a1,a2 = st.columns([.82,1.18], gap="large")
with a1:
    st.markdown(image_html("founder_portrait.jpg","Nageswari professional portrait","about-img"), unsafe_allow_html=True)
with a2:
    st.markdown("""
    <h3 style="color:#0b1d38;font-size:23px;margin-top:8px">Hello, I'm Nageswari.</h3>
    <p style="color:#64748b;line-height:1.85;font-size:15px">I’m an AI creator focused on combining creativity and technology to make digital work simpler, smarter and more engaging. Through Nageswari AI Services, I aim to help individuals, creators and businesses with creative content, web experiences and useful automation solutions.</p>
    <div class="quote">“My goal is to turn your ideas into clear, creative and practical digital solutions — one project at a time.”</div>
    <p style="color:#64748b;line-height:1.8;font-size:14px;margin-top:17px">Whether you need a promotional design, an AI-powered video, a professional landing page or a workflow that reduces repetitive work, let's discuss what would work best for your goal.</p>
    """, unsafe_allow_html=True)
    st.markdown('<div class="stat"><b>Creative thinking</b><span>Designs and content with a clear purpose</span></div><div class="stat"><b>Practical technology</b><span>Web experiences and automation workflows</span></div><div class="stat"><b>Collaborative process</b><span>Your goals and feedback guide the work</span></div>', unsafe_allow_html=True)

# Contact
st.markdown('<div class="section" id="contact"></div>', unsafe_allow_html=True)
contact_message = "Hi Nageswari, I visited your website and would like to discuss an AI service for my business."
link = wa_link(contact_message)
st.markdown(f"""
<div class="contact">
  <div class="kicker">Let's create something meaningful</div>
  <h2>Have a project in mind?</h2>
  <p>Tell me what you are looking to create. Let's discuss the right design, website, AI video or automation solution for your business.</p>
  <a class="cta" href="{link}" target="_blank">💬 Contact on WhatsApp</a>
  <p style="font-size:12px;margin-top:18px;color:#aebed2">Nageswari AI Services · Creative AI · Web Design · Automation</p>
</div>
""", unsafe_allow_html=True)

