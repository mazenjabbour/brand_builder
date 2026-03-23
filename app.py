import textwrap
import streamlit as st

st.set_page_config(page_title='Brand Builder App', page_icon='🎨', layout='wide')

MEDIUMS = [
    {
        'id': 'billboard',
        'name': 'Billboard',
        'aspect': 'Wide outdoor placement',
        'template': lambda ctx: f'''Create a photorealistic billboard advertisement featuring only the product "{ctx["product_name"]}". Product consistency is critical across all scenes: same packaging shape, same label design, same colors, same materials, same logo placement, same cap or lid, and same overall form factor. Show no people, no hands, no faces, and no body parts. Place the product prominently on a clean billboard in an urban setting. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Keep the composition premium, realistic, and uncluttered.'''
    },
    {
        'id': 'newspaper',
        'name': 'Newspaper',
        'aspect': 'Print editorial ad',
        'template': lambda ctx: f'''Create a newspaper advertisement mockup for the product "{ctx["product_name"]}". Preserve exact product consistency from the campaign: same packaging shape, same label design, same logo placement, same colors, and same materials. No people anywhere in the image. Present the product as a premium print ad embedded in a newspaper layout, with clean typography and a believable editorial environment. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Keep it realistic and suitable for print.'''
    },
    {
        'id': 'social',
        'name': 'Social Post',
        'aspect': 'Square social creative',
        'template': lambda ctx: f'''Create a square social media promotional post for the product "{ctx["product_name"]}". Maintain strict product consistency with the rest of the campaign: same packaging shape, same label design, same colors, same logo placement, and same materials. Do not include any people, hands, or faces. Product should be the hero object against a stylish branded background. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Make it polished, modern, and highly shareable.'''
    },
    {
        'id': 'magazine',
        'name': 'Magazine Ad',
        'aspect': 'Full-page editorial layout',
        'template': lambda ctx: f'''Create a full-page magazine advertisement for the product "{ctx["product_name"]}". Keep exact campaign consistency: same packaging shape, same label system, same logo placement, same colors, same materials, and same proportions. No people, hands, faces, or body parts. Show the product as the hero in a premium editorial composition with elegant typography and a luxury print feel. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Make it realistic and refined.'''
    },
    {
        'id': 'packaging',
        'name': 'Packaging Mockup',
        'aspect': 'Standalone product presentation',
        'template': lambda ctx: f'''Create a premium packaging mockup for the product "{ctx["product_name"]}". Preserve exact consistency with all campaign outputs: same packaging structure, same label design, same materials, same logo placement, same typography style, and same colors. No people or body parts. Present the product on a clean studio background with realistic lighting and subtle shadows. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Focus on premium product design fidelity.'''
    },
    {
        'id': 'website',
        'name': 'Website Hero',
        'aspect': 'Homepage banner concept',
        'template': lambda ctx: f'''Create a homepage hero banner visual for the product "{ctx["product_name"]}". Maintain strict product consistency across the brand campaign: same packaging shape, same label design, same colors, same materials, same logo placement, and same proportions. Do not include any people, hands, or faces. Show the product as the main focus in a clean modern website layout with premium spacing and branding. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Make it polished and commercial.'''
    },
    {
        'id': 'storefront',
        'name': 'Storefront Sign',
        'aspect': 'Retail branding application',
        'template': lambda ctx: f'''Create a storefront branding mockup featuring the product "{ctx["product_name"]}" as part of a retail display or window promotion. Preserve exact campaign consistency: same packaging shape, same label design, same colors, same materials, same logo placement, and same typography feel. No people in the scene. Present the product branding in a realistic retail storefront or window display, clean and premium. Brand direction: {ctx["brand_style"]}. Product description: {ctx["product_description"]}. Visual identity: primary colors {ctx["colors"]}. Packaging notes: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Keep the layout realistic and visually cohesive.'''
    },
]

DEFAULTS = {
    'product_name': 'Orca Glow Beverage',
    'product_description': 'A sleek sparkling botanical drink in a tall matte aluminum can with a minimalist premium label and subtle wave motifs.',
    'brand_style': 'modern, premium, clean, confident',
    'colors': 'deep navy, white, silver',
    'packaging': 'tall matte can, silver pull tab, centered logo, thin white type',
    'tagline': 'Clarity in Every Sip',
}

for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)

st.title('Brand Builder App')
st.caption('Describe one product and generate consistent campaign prompts across multiple media. No people in any image.')

left, right = st.columns([1, 1.4], gap='large')

with left:
    st.subheader('Product setup')
    st.session_state.product_name = st.text_input('Product name', st.session_state.product_name)
    st.session_state.product_description = st.text_area('Product description', st.session_state.product_description, height=120)
    st.session_state.brand_style = st.text_input('Brand style', st.session_state.brand_style)
    c1, c2 = st.columns(2)
    with c1:
        st.session_state.colors = st.text_input('Primary colors', st.session_state.colors)
    with c2:
        st.session_state.tagline = st.text_input('Tagline', st.session_state.tagline)
    st.session_state.packaging = st.text_area('Packaging notes', st.session_state.packaging, height=100)

    if st.button('Reset sample values', use_container_width=True):
        for k, v in DEFAULTS.items():
            st.session_state[k] = v
        st.rerun()

ctx = {
    'product_name': st.session_state.product_name,
    'product_description': st.session_state.product_description,
    'brand_style': st.session_state.brand_style,
    'colors': st.session_state.colors,
    'packaging': st.session_state.packaging,
    'tagline': st.session_state.tagline,
}

master_prompt = f'''Use this product as a locked visual reference across every output: {ctx["product_name"]}. Description: {ctx["product_description"]}. Brand style: {ctx["brand_style"]}. Colors: {ctx["colors"]}. Packaging rules: {ctx["packaging"]}. Tagline: {ctx["tagline"]}. Across all generated campaign images, preserve the exact same product identity with no variation in packaging, proportions, logo placement, typography style, or color palette. Never include people, hands, faces, or body parts.'''

with right:
    st.subheader('Master consistency prompt')
    st.code(textwrap.fill(master_prompt, width=110), language=None)
    st.download_button('Download master prompt', data=master_prompt, file_name='master_prompt.txt', use_container_width=True)

    st.subheader('Campaign scenes')
    tabs = st.tabs([m['name'] for m in MEDIUMS])
    for medium, tab in zip(MEDIUMS, tabs):
        prompt = medium['template'](ctx)
        with tab:
            st.markdown(f'**{medium["aspect"]}**')
            st.code(textwrap.fill(prompt, width=110), language=None)
            st.download_button(
                f'Download {medium["name"]} prompt',
                data=prompt,
                file_name=f'{medium["id"]}_prompt.txt',
                key=f'dl_{medium["id"]}',
                use_container_width=True,
            )

st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown('**Brand rules**')
    st.write('One shared product identity across every prompt.')
    st.write('No people, hands, faces, or body parts in any output.')
with col2:
    st.markdown('**Best use**')
    st.write('Concept development for new products and campaigns.')
    st.write('Fast prompt prep for multi-format brand exploration.')
with col3:
    st.markdown('**Deploy**')
    st.write('Streamlit Cloud main file path: `app.py`')
    st.write('Python version: 3.11 recommended')
