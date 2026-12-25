import os
import streamlit as st

st.set_page_config(page_title="MotionFlow AI", page_icon="🎬", layout="wide")

st.title("🎬 MotionFlow AI")
st.caption("An AI-assisted creative toolkit for startup launch videos, explainers, and product demos.")
st.info("MVP: create structured creative outputs from a product brief. Add an Anthropic API key in the sidebar to generate richer outputs with Claude; without a key, built-in templates still work.")

with st.sidebar:
    st.header("Generation settings")
    use_claude = st.toggle("Use Claude API", value=bool(os.getenv("ANTHROPIC_API_KEY")))
    api_key = st.text_input("Anthropic API key", type="password", help="Optional. Used only for this session; alternatively set ANTHROPIC_API_KEY in your environment.")
    model = st.selectbox("Claude model", ["claude-sonnet-4-20250514", "claude-3-7-sonnet-20250219"], index=0)
    st.caption("Never commit API keys to GitHub.")

st.subheader("1. Project brief")
col1, col2 = st.columns(2)
with col1:
    company = st.text_input("Company / product name", placeholder="e.g. Acme")
    audience = st.text_input("Target audience", placeholder="e.g. Founders and product teams")
    product = st.text_area("What does the product do?", height=110, placeholder="Describe the product in plain language...")
with col2:
    problem = st.text_area("Problem it solves", height=110, placeholder="What pain point does the audience experience?")
    differentiator = st.text_area("Key differentiator", height=80, placeholder="What makes it different?")
    cta = st.text_input("Call to action", placeholder="e.g. Start your free trial")

format_type = st.selectbox("Choose a deliverable", ["Creative brief", "Explainer video script", "Storyboard", "AI visual prompt pack", "Complete launch package"])
duration = st.select_slider("Target video duration", options=["15 seconds", "30 seconds", "45 seconds", "60 seconds", "90 seconds", "2 minutes"], value="60 seconds")
style = st.selectbox("Visual direction", ["Clean, minimal SaaS", "Bold, energetic startup", "Premium, cinematic technology", "Playful, colourful product-led", "Editorial, typography-led"])
voice = st.selectbox("Tone of voice", ["Clear and confident", "Friendly and approachable", "Bold and disruptive", "Premium and considered"])

def build_prompt():
    return f"""You are a senior creative director and motion designer helping a startup communicate its product.
Create a {format_type.lower()} for:
Company: {company}
Product: {product}
Audience: {audience}
Problem: {problem}
Differentiator: {differentiator}
CTA: {cta}
Duration: {duration}
Visual direction: {style}
Tone: {voice}

Make the output practical for a motion designer. Avoid generic marketing language and unsupported claims.
For scripts, include voiceover, on-screen text, and visual direction. For storyboards, use numbered scenes with timing, voiceover, visuals, and transitions. For prompt packs, make each prompt self-contained and specify composition, lighting, motion, and aspect ratio.
"""

def local_output():
    name = company.strip() or "Your product"
    audience_text = audience.strip() or "your target customers"
    product_text = product.strip() or "[Add a product description]"
    problem_text = problem.strip() or "[Describe the customer problem]"
    diff_text = differentiator.strip() or "[Add your differentiator]"
    cta_text = cta.strip() or "Learn more"
    return f"""# {name} — {format_type}

## Creative foundation
- **Audience:** {audience_text}
- **Core problem:** {problem_text}
- **Product:** {product_text}
- **Differentiator:** {diff_text}
- **CTA:** {cta_text}
- **Duration:** {duration}
- **Visual direction:** {style}
- **Tone:** {voice}

## Creative brief
Create a concise, visually-led video that makes the product easy to understand. Open with a recognizable audience problem, introduce the product as the solution, demonstrate its most important value, and close with one clear call to action.

## Suggested structure
1. **Hook (0–10%)** — Show the audience's pain point with a bold visual metaphor.
2. **Problem (10–30%)** — Make the friction tangible through a relatable scenario or UI moment.
3. **Solution (30–55%)** — Introduce {name} and show the product in context.
4. **Value (55–85%)** — Highlight the differentiator with focused UI animation and supporting motion graphics.
5. **Close (85–100%)** — Resolve the visual story and present: “{cta_text}”.

## Production notes
- Keep one main message per scene.
- Use real product UI wherever possible; label placeholder UI clearly.
- Prioritize readable typography and purposeful transitions.
- Validate all product claims with the client before publishing.

## Starter voiceover
“Work shouldn't be harder than it needs to be. {problem_text} {name} helps {audience_text.lower()} move forward with a clearer, simpler way to get things done. {diff_text} Ready to see what's possible? {cta_text}.”

## Starter visual prompt
A polished {style.lower()} product film for {name}. Show a clear visual metaphor for: {problem_text}. Transition into elegant product interface moments that communicate: {product_text}. Restrained motion design, intentional camera movement, refined typography-safe negative space, premium lighting, 16:9 composition. No invented logos, no unreadable interface text, no unsupported product claims.
"""

def generate_with_claude(prompt, key, model_name):
    try:
        import anthropic
        client = anthropic.Anthropic(api_key=key)
        message = client.messages.create(
            model=model_name,
            max_tokens=3000,
            messages=[{"role": "user", "content": prompt}]
        )
        return "\n".join(block.text for block in message.content if getattr(block, "type", "") == "text")
    except ImportError:
        st.error("The Anthropic SDK is not installed. Run: pip install -r requirements.txt")
    except Exception as exc:
        st.error(f"Claude request failed: {exc}")
    return None

if st.button("✨ Generate creative output", type="primary", use_container_width=True):
    if not company.strip() or not product.strip():
        st.warning("Please enter at least the company name and product description.")
    else:
        prompt = build_prompt()
        key = api_key.strip() or os.getenv("ANTHROPIC_API_KEY", "")
        if use_claude and key:
            with st.spinner("Creating your output with Claude..."):
                result = generate_with_claude(prompt, key, model)
            if result:
                st.session_state["output"] = result
        else:
            st.session_state["output"] = local_output()
            if use_claude and not key:
                st.warning("No API key found. Showing the built-in template output instead.")

if "output" in st.session_state:
    st.divider()
    st.subheader("2. Your creative output")
    st.markdown(st.session_state["output"])
    st.download_button(
        "⬇️ Download as Markdown",
        data=st.session_state["output"],
        file_name="motionflow-creative-output.md",
        mime="text/markdown",
        use_container_width=True
    )

st.divider()
st.caption("MotionFlow AI is an independent open-source project. Review generated content, product claims, and AI visuals before client delivery.")
