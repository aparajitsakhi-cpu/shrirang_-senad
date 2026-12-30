
import streamlit as st

st.set_page_config(
    page_title="Shrirang Senad | Portfolio",
    page_icon="💼",
    layout="wide"
)


st.html("""

<nav class="main-navigation">

    <a href="#home" class="nav-logo">SS.</a>

    <div class="nav-links">
        <a href="#home">Home</a>
        <a href="#pipeline">Journey</a>
        <a href="#research-portfolio">Research</a>
        <a href="#certifications-skills">Expertise</a>
        <a href="#leadership-activities">Activities</a>
        <a href="#contact">Contact</a>
    </div>

    <div class="nav-progress">
        <div class="nav-progress-fill" id="navProgressFill"></div>
    </div>

</nav>

<style>
.main-navigation {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    z-index: 999999;
    box-sizing: border-box;
    padding: 18px 7%;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: rgba(11, 13, 16, 0.96);
    border-bottom: 1px solid #34383D;
    backdrop-filter: blur(12px);
}

.nav-logo {
    color: #D6B978 !important;
    font-family: Georgia, serif;
    font-size: 27px;
    font-weight: bold;
    text-decoration: none !important;
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 27px;
}

.nav-links a {
    color: #A8ADB5 !important;
    text-decoration: none !important;
    font-family: Arial, sans-serif;
    font-size: 12px;
    transition: color 0.3s ease;
}

.nav-links a:hover {
    color: #D6B978 !important;
}

html {
    scroll-behavior: smooth;
    scroll-padding-top: 85px;
}

@media (max-width: 750px) {
    .main-navigation {
        padding: 15px 5%;
        align-items: flex-start;
    }

    .nav-links {
        gap: 12px;
        flex-wrap: wrap;
        justify-content: flex-end;
        max-width: 80%;
    }

    .nav-links a {
        font-size: 10px;
    }
}
</style>
""")


# ================= CSS DESIGN =================

st.markdown("""
<style>

.stApp {
    background-color: #0B0D10;
    color: #FFFFFF;
}

.block-container {
    max-width: 1450px;
    padding-top: 35px;
    padding-bottom: 50px;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.nav-name {
    color: #E9E5DC;
    font-size: 21px;
    font-weight: bold;
    letter-spacing: 1px;
    margin-top: 65px;
    padding-top: 15px;
    padding-bottom: 10px;
    position: relative;
    z-index: 1;
}

.hero-title {
    color: #F5F2ED;
    font-family: Arial, sans-serif;
    font-size: clamp(55px, 6vw, 85px);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -3px;
}

.gold-dot {
    color: #D6B978;
}

.tagline {
    color: #D6B978;
    font-size: 24px;
    font-weight: 600;
    line-height: 1.5;
    margin-top: 28px;
}

.intro {
    color: #B8B8B8;
    font-size: 17px;
    line-height: 1.8;
    margin-top: 20px;
    max-width: 550px;
}

.sticky-note {
    background: #E9DCA9;
    color: #39372E;
    padding: 32px;
    min-height: 330px;
    box-shadow: 5px 12px 30px rgba(0,0,0,0.4);
    border-radius: 3px;
    transform: rotate(2deg);
}

.sticky-title {
    font-size: 27px;
    font-weight: bold;
    color: #343027;
    margin-bottom: 18px;
}

.sticky-text {
    font-size: 15px;
    line-height: 1.7;
    color: #494536;
}

.sticky-divider {
    border-top: 1px solid #B9AC83;
    margin: 18px 0;
}

.sticky-sign {
    text-align: right;
    font-style: italic;
    color: #746A4E;
    margin-top: 20px;
}

.stDownloadButton {
    margin-top: 25px;
}

.stDownloadButton button {
    background: transparent;
    color: #FFFFFF;
    border: 1px solid #D6B978;
    border-radius: 30px;
    padding: 12px 25px;
    transition: 0.3s;
}

.stDownloadButton button:hover {
    background: #D6B978;
    color: #0B0D10;
    border-color: #D6B978;
}

hr {
    border-color: #30343A;
}

@media (max-width: 768px) {
    .hero-title {
        font-size: 52px;
    }

    .tagline {
        font-size: 19px;
    }

    .sticky-note {
        transform: rotate(0deg);
    }
}

</style>
""", unsafe_allow_html=True)


# ================= NAVIGATION =================

st.html("""
<div class="nav-name">
    shrirang.senad
</div>
""")

st.divider()


# ================= HOMEPAGE =================
st.html('<div id="home"></div>')

left, right = st.columns(
    [1.15, 0.85],
    gap="large"
)


# ================= LEFT SECTION =================

with left:

    st.html("""
    <div style="padding-top: 65px;">

        <div class="hero-title">
            SHRIRANG<br>
            SENAD<span class="gold-dot">.</span>
        </div>

        <div class="tagline">
            Finance | Investment | Risk Management
        </div>

        <div class="intro">
            Exploring financial markets, investment analysis
            and risk management through research, academic
            learning and strategic thinking.
        </div>

    </div>
    """)


# ================= RIGHT SECTION =================

with right:

    st.html("""
    <div class="sticky-note">

        <div class="sticky-title">
            AT A GLANCE
        </div>

        <div class="sticky-text">
            Finance enthusiast with a strong academic
            foundation and an interest in investment
            research, financial markets and valuation.
        </div>

        <div class="sticky-divider"></div>

        <div class="sticky-text">
            <b>CFA</b> — All 3 levels cleared<br>
            <b>BBA</b> — 9.67 CGPA<br>
            <b>FRM</b> — Preparing<br>
            <b>MA Economics</b> — Ongoing
        </div>

        <div class="sticky-divider"></div>

        <div class="sticky-text">
            Equity Research · Financial Modelling · Valuation
        </div>

        <div class="sticky-sign">
            — Shrirang
        </div>

    </div>
    """)

    # ================= DOWNLOAD CV =================

    try:

        with open("Shrirang Senad- CV - Copy.pdf", "rb") as pdf_file:
            st.download_button(
                label="Download CV",
                data=pdf_file,
                file_name="Shrirang_Senad_CV.pdf",
                mime="application/pdf"
            )
    except FileNotFoundError:

        st.warning(
            "Place Shrirang Senad- CV - Copy.pdf "
            "in the same folder as main.py"
        )

st.html("""
<section class="pipeline-section" id="pipeline">

    <div class="pipeline-heading">
        <p class="pipeline-label">THE JOURNEY SO FAR</p>
        <h2>Professional Pipeline</h2>
        <p class="pipeline-intro">
            An evolving journey through academics,
            professional qualifications and financial expertise.
        </p>
    </div>

    <div class="timeline">

        <div class="timeline-line"></div>
        <div class="timeline-progress"></div>

        <div class="timeline-item">
            <div class="timeline-marker">01</div>
            <div class="timeline-card">
                <span class="timeline-year">2022 — 2025</span>
                <h3>Bachelor of Business Administration</h3>
                <p class="institution">Nagpur University</p>
                <p>Graduated as the batch topper with a strong academic record.</p>
                <div class="timeline-details">
                    <span>9.67 CGPA</span>
                    <span class="status completed">Completed</span>
                </div>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">02</div>
            <div class="timeline-card">
                <span class="timeline-year">2025 — 2026</span>
                <h3>Diploma in Corporate Law</h3>
                <p class="institution">Symbiosis Law School, Pune</p>
                <p>Developed an understanding of corporate law and its relevance to business and finance.</p>
                <div class="timeline-details">
                    <span>7.65 CGPA</span>
                    <span class="status completed">Completed</span>
                </div>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">03</div>
            <div class="timeline-card">
                <span class="timeline-year">2026</span>
                <h3>Chartered Financial Analyst (CFA)</h3>
                <p class="institution">CFA Institute</p>
                <p>Successfully cleared all three CFA levels on the first attempt.</p>
                <div class="timeline-details">
                    <span>All 3 Levels Cleared</span>
                    <span class="status completed">Completed</span>
                </div>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">04</div>
            <div class="timeline-card">
                <span class="timeline-year">2026 — 2027</span>
                <h3>Financial Risk Manager (FRM)</h3>
                <p class="institution">GARP</p>
                <p>Preparing for FRM Part I and Part II, focusing on risk management and quantitative analysis.</p>
                <div class="timeline-details">
                    <span>Part I & II Preparation</span>
                    <span class="status ongoing">Preparing</span>
                </div>
            </div>
        </div>

        <div class="timeline-item">
            <div class="timeline-marker">05</div>
            <div class="timeline-card">
                <span class="timeline-year">2026 — 2028</span>
                <h3>Master of Arts in Economics</h3>
                <p class="institution">Andhra University</p>
                <p>Pursuing postgraduate studies in economics and analytical concepts.</p>
                <div class="timeline-details">
                    <span>Online Master's Programme</span>
                    <span class="status ongoing">Ongoing</span>
                </div>
            </div>
        </div>

    </div>
</section>

<style>
.pipeline-section {
    background: #0B0D10;
    color: #E0E4EA;
    padding: 100px 10% 120px;
    font-family: Georgia, serif;
}

.pipeline-heading {
    text-align: left;
    margin-bottom: 75px;
}

.pipeline-label {
    color: #D6B978;
    letter-spacing: 4px;
    font-size: 12px;
}

.pipeline-heading h2 {
    color: #D6B978;
    font-size: 44px;
    font-weight: 500;
}

.pipeline-intro {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 15px;
}

.timeline {
    position: relative;
    max-width: 950px;
    padding-left: 75px;
}

.timeline-line,
.timeline-progress {
    position: absolute;
    left: 22px;
    top: 20px;
    width: 2px;
}

.timeline-line {
    height: calc(100% - 40px);
    background: #34383D;
}

.timeline-progress {
    height: 0;
    background: #D6B978;
    box-shadow: 0 0 12px #D6B978;
}

.timeline-item {
    position: relative;
    margin-bottom: 65px;
    opacity: 0.85;
    transform: translateY(15px);
    transition: all 0.6s ease;
}

.timeline-item.active {
    opacity: 1;
    transform: translateY(0);
}

.timeline-marker {
    position: absolute;
    left: -75px;
    top: 25px;
    width: 46px;
    height: 46px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #15191F;
    border: 1px solid #716448;
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 13px;
    z-index: 2;
}

.timeline-item.active .timeline-marker {
    background: #D6B978;
    color: #0B0D10;
    box-shadow: 0 0 18px #D6B978;
}

.timeline-card {
    width: 100%;
    background: #15191F;
    border: 1px solid #34383D;
    border-radius: 5px;
    padding: 30px;
}

.timeline-item.active .timeline-card {
    border-color: #B89B5E;
}

.timeline-year {
    color: #D6B978;
    font-size: 13px;
    letter-spacing: 2px;
    font-family: Arial, sans-serif;
}

.timeline-card h3 {
    color: #F1E8D5;
    font-size: 22px;
    margin: 16px 0 8px;
}

.timeline-card p {
    color: #AEB4BD;
    font-size: 14px;
    line-height: 1.7;
    font-family: Arial, sans-serif;
}

.timeline-card .institution {
    color: #D6B978;
    font-size: 13px;
}

.timeline-details {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
    border-top: 1px solid #34383D;
    padding-top: 18px;
    margin-top: 20px;
    color: #E5D3A8;
    font-size: 12px;
    font-family: Arial, sans-serif;
}

.status {
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 11px;
}

.completed {
    color: #D6B978;
    border: 1px solid #8D7546;
}

.ongoing {
    color: #A9C5E8;
    border: 1px solid #536D8D;
}

@media (max-width: 750px) {
    .pipeline-section {
        padding: 70px 6%;
    }

    .pipeline-heading h2 {
        font-size: 32px;
    }

    .timeline {
        padding-left: 60px;
    }

    .timeline-line,
    .timeline-progress {
        left: 17px;
    }

    .timeline-marker {
        left: -60px;
        width: 38px;
        height: 38px;
    }

    .timeline-card {
        padding: 22px;
    }
}
</style>

<script>
(function () {
    const section = document.querySelector(".pipeline-section");
    if (!section) return;

    const timeline = section.querySelector(".timeline");
    const progress = section.querySelector(".timeline-progress");
    const items = section.querySelectorAll(".timeline-item");

    function updateTimeline() {
        const trigger = window.innerHeight * 0.65;

        items.forEach(function(item) {
            const marker = item.querySelector(".timeline-marker");

            if (marker.getBoundingClientRect().top < trigger) {
                item.classList.add("active");
            } else {
                item.classList.remove("active");
            }
        });

        const first = items[0].querySelector(".timeline-marker");
        const last = items[items.length - 1].querySelector(".timeline-marker");

        const start = first.getBoundingClientRect().top;
        const end = last.getBoundingClientRect().top;

        const percentage = Math.max(
            0,
            Math.min(100, ((trigger - start) / (end - start)) * 100)
        );

        progress.style.height = percentage + "%";
    }

    window.addEventListener("scroll", updateTimeline, {passive: true});
    window.addEventListener("resize", updateTimeline);
    updateTimeline();
})();
</script>
""", unsafe_allow_javascript=True)

st.html("""
<section class="research-section" id="research-portfolio">

    <div class="research-heading">
        <p class="research-label">RESEARCH & ANALYSIS</p>
        <h2>Research Portfolio</h2>
        <p class="research-intro">
            Exploring companies, industries and investment
            opportunities through fundamental research.
        </p>
    </div>

    <div class="research-grid">

        <!-- PROJECT 01 -->
        <details class="research-card">
            <summary>
                <div class="project-top">
                    <span class="project-number">01 / EQUITY RESEARCH</span>
                    <span class="project-arrow">↗</span>
                </div>

                <h3>Metro Brands Ltd.</h3>
                <p class="project-sector">Retail · Footwear & Lifestyle</p>

                <div class="project-line"></div>

                <p class="project-description">
                    An in-depth study of the company's financial
                    position, industry standing and valuation.
                </p>

                <span class="view-project">VIEW RESEARCH +</span>
            </summary>

            <div class="research-details">
                <h4>Research Overview</h4>
                <p>
                    An equity research study examining the
                    company's business performance, competitive
                    position and long-term growth potential.
                </p>

                <h4>Areas of Analysis</h4>
                <ul>
                    <li>Company and industry analysis</li>
                    <li>SWOT analysis and brand strength</li>
                    <li>Management and shareholding structure</li>
                    <li>Financial ratio analysis</li>
                    <li>Valuation and financial forecasts through FY30</li>
                </ul>

                <p class="research-type">EQUITY RESEARCH REPORT</p>
            </div>
        </details>

        <!-- PROJECT 02 -->
        <details class="research-card">
            <summary>
                <div class="project-top">
                    <span class="project-number">02 / EQUITY RESEARCH</span>
                    <span class="project-arrow">↗</span>
                </div>

                <h3>Zydus Lifesciences Ltd.</h3>
                <p class="project-sector">Pharmaceuticals · Healthcare</p>

                <div class="project-line"></div>

                <p class="project-description">
                    A company and sector research study focused
                    on financial performance and growth prospects.
                </p>

                <span class="view-project">VIEW RESEARCH +</span>
            </summary>

            <div class="research-details">
                <h4>Research Overview</h4>
                <p>
                    A pharmaceutical sector research project
                    evaluating the company's operations,
                    financial position and industry presence.
                </p>

                <h4>Areas of Analysis</h4>
                <ul>
                    <li>Pharmaceutical industry analysis</li>
                    <li>Company operations and business position</li>
                    <li>Financial performance</li>
                    <li>Management quality</li>
                    <li>Growth prospects and industry standing</li>
                </ul>

                <p class="research-type">EQUITY RESEARCH REPORT</p>
            </div>
        </details>

        <!-- PROJECT 03 -->
        <details class="research-card">
            <summary>
                <div class="project-top">
                    <span class="project-number">03 / BANKING RESEARCH</span>
                    <span class="project-arrow">↗</span>
                </div>

                <h3>Karur Vysya Bank Ltd.</h3>
                <p class="project-sector">Banking · Financial Services</p>

                <div class="project-line"></div>

                <p class="project-description">
                    An ongoing banking research project examining
                    financial health and asset quality.
                </p>

                <span class="view-project">VIEW RESEARCH +</span>
            </summary>

            <div class="research-details">
                <h4>Research Overview</h4>
                <p>
                    An ongoing banking sector study focused on
                    the bank's financial strength, asset quality
                    and competitive position.
                </p>

                <h4>Areas of Analysis</h4>
                <ul>
                    <li>Asset quality assessment</li>
                    <li>Capital adequacy</li>
                    <li>Balance sheet and investment quality</li>
                    <li>Peer comparison</li>
                    <li>Net Interest Margin (NIM)</li>
                    <li>Provision Coverage Ratio (PCR)</li>
                    <li>Slippages and CASA</li>
                    <li>Liability structure</li>
                </ul>

                <p class="research-type">ONGOING RESEARCH</p>
            </div>
        </details>

    </div>
</section>

<style>
.research-section {
    background: #0B0D10;
    color: #E0E4EA;
    padding: 110px 7% 120px;
    font-family: Georgia, serif;
}

.research-heading {
    text-align: left;
    margin-bottom: 65px;
}

.research-label {
    color: #D6B978;
    letter-spacing: 4px;
    font-size: 12px;
    font-family: Arial, sans-serif;
}

.research-heading h2 {
    color: #D6B978;
    font-size: 44px;
    font-weight: 500;
    margin: 15px 0;
}

.research-intro {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 15px;
}

.research-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 25px;
    max-width: 1200px;
}

.research-card {
    background: #15191F;
    border: 1px solid #34383D;
    padding: 32px;
    border-radius: 5px;
    transition: border-color 0.3s ease,
                transform 0.3s ease;
}

.research-card:hover {
    border-color: #B89B5E;
    transform: translateY(-4px);
}

.research-card summary {
    list-style: none;
    cursor: pointer;
}

.research-card summary::-webkit-details-marker {
    display: none;
}

.project-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.project-number {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 11px;
    letter-spacing: 2px;
}

.project-arrow {
    color: #D6B978;
    font-size: 25px;
}

.research-card h3 {
    color: #F1E8D5;
    font-size: 26px;
    font-weight: 500;
    margin: 35px 0 10px;
}

.project-sector {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 12px;
    letter-spacing: 1px;
}

.project-line {
    height: 1px;
    background: #34383D;
    margin: 25px 0;
}

.project-description {
    color: #AEB4BD;
    font-family: Arial, sans-serif;
    font-size: 14px;
    line-height: 1.8;
    min-height: 50px;
}

.view-project {
    display: inline-block;
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 11px;
    letter-spacing: 2px;
    margin-top: 25px;
}

.research-details {
    border-top: 1px solid #51462F;
    margin-top: 25px;
    padding-top: 22px;
}

.research-details h4 {
    color: #D6B978;
    font-size: 16px;
    font-weight: 500;
    margin: 20px 0 10px;
}

.research-details p,
.research-details li {
    color: #AEB4BD;
    font-family: Arial, sans-serif;
    font-size: 13px;
    line-height: 1.8;
}

.research-details ul {
    padding-left: 20px;
}

.research-type {
    color: #D6B978 !important;
    font-size: 11px !important;
    letter-spacing: 2px;
    margin-top: 25px;
}

@media (max-width: 750px) {
    .research-section {
        padding: 75px 6%;
    }

    .research-heading h2 {
        font-size: 34px;
    }

    .research-grid {
        grid-template-columns: 1fr;
    }

    .research-card {
        padding: 24px;
    }
}
</style>
""")
st.html("""
<section class="credentials-section" id="certifications-skills">

    <div class="credentials-heading">
        <p class="credentials-label">KNOWLEDGE & EXPERTISE</p>
        <h2>Certifications & Skills</h2>
        <p class="credentials-intro">
            Building a strong foundation in financial analysis,
            investment research and business management.
        </p>
    </div>

    <div class="credentials-layout">

        <div class="certifications-column">
            <h3 class="column-heading">Certifications</h3>

            <div class="cert-card">
                <span class="cert-number">01</span>
                <div>
                    <h4>Equity Research Cohort</h4>
                    <p>Valuation School</p>
                </div>
            </div>

            <div class="cert-card">
                <span class="cert-number">02</span>
                <div>
                    <h4>NISM Series XV</h4>
                    <p>Research Analyst Certification</p>
                </div>
            </div>

            <div class="cert-card">
                <span class="cert-number">03</span>
                <div>
                    <h4>Financial Modeling & Fundamental Analysis</h4>
                    <p>Udemy</p>
                </div>
            </div>

            <div class="cert-card">
                <span class="cert-number">04</span>
                <div>
                    <h4>Operations Management</h4>
                    <p>Udemy</p>
                </div>
            </div>

            <div class="cert-card">
                <span class="cert-number">05</span>
                <div>
                    <h4>Principles of Management</h4>
                    <p>NPTEL</p>
                </div>
            </div>

            <div class="cert-card">
                <span class="cert-number">06</span>
                <div>
                    <h4>Human Resource Management</h4>
                    <p>NPTEL</p>
                </div>
            </div>

        </div>

        <div class="skills-column">
            <h3 class="column-heading">Core Skills</h3>

            <div class="skills-box">

                <div class="skill-item">
                    <span>01</span>
                    Financial Modeling
                </div>

                <div class="skill-item">
                    <span>02</span>
                    Equity Research
                </div>

                <div class="skill-item">
                    <span>03</span>
                    Sector Analysis
                </div>

                <div class="skill-item">
                    <span>04</span>
                    MS Excel
                </div>

                <div class="skill-item">
                    <span>05</span>
                    AI for Financial Analysis
                </div>

                <div class="skill-item">
                    <span>06</span>
                    Valuation
                </div>

            </div>

            <div class="skills-note">
                <p>AREAS OF INTEREST</p>
                <h4>Investment Analysis</h4>
                <h4>Financial Markets</h4>
                <h4>Risk Management</h4>
            </div>

        </div>

    </div>

</section>

<style>
.credentials-section {
    background: #0B0D10;
    color: #E0E4EA;
    padding: 110px 7% 120px;
    font-family: Georgia, serif;
}

.credentials-heading {
    text-align: left;
    margin-bottom: 65px;
}

.credentials-label {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 12px;
    letter-spacing: 4px;
}

.credentials-heading h2 {
    color: #D6B978;
    font-size: 44px;
    font-weight: 500;
    margin: 15px 0;
}

.credentials-intro {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 15px;
    line-height: 1.7;
}

.credentials-layout {
    display: grid;
    grid-template-columns: 1.2fr 0.8fr;
    gap: 65px;
    max-width: 1200px;
}

.column-heading {
    color: #F1E8D5;
    font-size: 23px;
    font-weight: 500;
    margin-bottom: 28px;
    border-bottom: 1px solid #51462F;
    padding-bottom: 18px;
}

.cert-card {
    display: flex;
    align-items: flex-start;
    gap: 22px;
    padding: 22px 15px;
    border-bottom: 1px solid #292E35;
    transition: background 0.3s ease;
}

.cert-card:hover {
    background: #15191F;
}

.cert-number {
    color: #D6B978;
    font-size: 13px;
    letter-spacing: 1px;
    padding-top: 4px;
}

.cert-card h4 {
    color: #E9E2D4;
    font-size: 16px;
    font-weight: 500;
    margin: 0 0 7px;
}

.cert-card p {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 12px;
    margin: 0;
}

.skills-box {
    background: #15191F;
    border: 1px solid #34383D;
    padding: 15px 25px;
}

.skill-item {
    display: flex;
    align-items: center;
    gap: 20px;
    padding: 17px 0;
    border-bottom: 1px solid #34383D;
    color: #E0E4EA;
    font-family: Arial, sans-serif;
    font-size: 14px;
}

.skill-item:last-child {
    border-bottom: none;
}

.skill-item span {
    color: #D6B978;
    font-size: 11px;
}

.skills-note {
    margin-top: 30px;
    padding: 25px;
    border-left: 2px solid #D6B978;
    background: #15191F;
}

.skills-note p {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 11px;
    letter-spacing: 2px;
    margin-bottom: 18px;
}

.skills-note h4 {
    color: #DCE0E5;
    font-size: 15px;
    font-weight: 400;
    margin: 12px 0;
}

@media (max-width: 750px) {
    .credentials-section {
        padding: 75px 6%;
    }

    .credentials-heading h2 {
        font-size: 34px;
    }

    .credentials-layout {
        grid-template-columns: 1fr;
        gap: 50px;
    }
}
</style>
""")

st.html("""
<section class="activities-section" id="leadership-activities">

    <div class="activities-heading">
        <p class="activities-label">BEYOND PROFESSIONAL PURSUITS</p>
        <h2>Leadership & Activities</h2>
        <p class="activities-intro">
            Experiences that reflect leadership, collaboration,
            initiative and involvement beyond academics.
        </p>
    </div>

    <div class="activities-container">

        <div class="activity-card">
            <span class="activity-number">01</span>
            <div class="activity-content">
                <p class="activity-category">VOLUNTEERING · RECOGNITION</p>
                <h3>Agresar Foundation</h3>
                <p>
                    Recognised with the Best Volunteer Award for
                    contribution to the "Be Eke Be" initiative, 2023.
                </p>
                <span class="activity-highlight">Best Volunteer Award</span>
            </div>
        </div>

        <div class="activity-card">
            <span class="activity-number">02</span>
            <div class="activity-content">
                <p class="activity-category">LEADERSHIP</p>
                <h3>Team Leader — Be Eke Be</h3>
                <p>
                    Took on team leadership responsibilities
                    during the 2023 initiative.
                </p>
                <span class="activity-highlight">Team Leadership · 2023</span>
            </div>
        </div>

        <div class="activity-card">
            <span class="activity-number">03</span>
            <div class="activity-content">
                <p class="activity-category">EDITORIAL · COLLEGE ACTIVITIES</p>
                <h3>College Magazine Editorial Committee</h3>
                <p>
                    Participated in the college magazine's
                    editorial committee.
                </p>
                <span class="activity-highlight">2023 — 2024</span>
            </div>
        </div>

        <div class="activity-card">
            <span class="activity-number">04</span>
            <div class="activity-content">
                <p class="activity-category">EVENT PARTICIPATION</p>
                <h3>Carnival Fiesta</h3>
                <p>
                    Participated in the college event and
                    extracurricular activities.
                </p>
                <span class="activity-highlight">2023</span>
            </div>
        </div>

        <div class="activity-card">
            <span class="activity-number">05</span>
            <div class="activity-content">
                <p class="activity-category">ACADEMIC · PUBLIC ENGAGEMENT</p>
                <h3>National Student Parliament</h3>
                <p>
                    Participated in the National Student
                    Parliament initiative.
                </p>
                <span class="activity-highlight">2023</span>
            </div>
        </div>

        <div class="activity-card">
            <span class="activity-number">06</span>
            <div class="activity-content">
                <p class="activity-category">CREATIVE INTEREST</p>
                <h3>Cosplay</h3>
                <p>
                    Creative participation in cosplay and
                    character-based activities.
                </p>
                <span class="activity-highlight">Creative Expression</span>
            </div>
        </div>

    </div>
</section>

<style>
.activities-section {
    background: #0B0D10;
    color: #E0E4EA;
    padding: 110px 7% 120px;
    font-family: Georgia, serif;
}

.activities-heading {
    text-align: left;
    margin-bottom: 65px;
}

.activities-label {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 12px;
    letter-spacing: 4px;
}

.activities-heading h2 {
    color: #D6B978;
    font-size: 44px;
    font-weight: 500;
    margin: 15px 0;
}

.activities-intro {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 15px;
    line-height: 1.7;
}

.activities-container {
    max-width: 1100px;
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
}

.activity-card {
    display: flex;
    gap: 25px;
    background: #15191F;
    border: 1px solid #34383D;
    padding: 30px;
    border-radius: 5px;
    transition: border-color 0.3s ease,
                transform 0.3s ease;
}

.activity-card:hover {
    border-color: #B89B5E;
    transform: translateY(-4px);
}

.activity-number {
    color: #D6B978;
    font-size: 14px;
    letter-spacing: 1px;
    padding-top: 3px;
}

.activity-content {
    flex: 1;
}

.activity-category {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 10px;
    letter-spacing: 2px;
    line-height: 1.6;
}

.activity-content h3 {
    color: #F1E8D5;
    font-size: 20px;
    font-weight: 500;
    margin: 15px 0 10px;
}

.activity-content p:not(.activity-category) {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 13px;
    line-height: 1.8;
}

.activity-highlight {
    display: inline-block;
    color: #D6B978;
    border: 1px solid #51462F;
    padding: 7px 12px;
    font-family: Arial, sans-serif;
    font-size: 11px;
    margin-top: 15px;
}

@media (max-width: 750px) {
    .activities-section {
        padding: 75px 6%;
    }

    .activities-heading h2 {
        font-size: 34px;
    }

    .activities-container {
        grid-template-columns: 1fr;
    }

    .activity-card {
        padding: 22px;
    }
}
</style>
""")

st.html("""
<section class="contact-section" id="contact">

    <p class="contact-label">LET'S CONNECT</p>

    <h2>Have an Opportunity<br>
        <span>or a Conversation in Mind?</span>
    </h2>

    <p class="contact-description">
        Open to meaningful professional connections,
        discussions around finance and investment,
        and opportunities to learn and contribute.
    </p>

   
<div class="contact-details">

    <p>
        <span>EMAIL</span>
        <a href="https://mail.google.com/mail/?view=cm&to=shrirangsenad@gmail.com"
           target="_blank"
           rel="noopener noreferrer">
            shrirangsenad@gmail.com ↗
        </a>
    </p>

    <p>
        <span>LINKEDIN</span>
        <a href="https://www.linkedin.com/in/shrirangsenad/"
           target="_blank"
           rel="noopener noreferrer">
            linkedin.com/in/shrirangsenad ↗
        </a>
    </p>

</div>
 




</section>

<style>
.contact-section {
    background: #0B0D10;
    color: #E0E4EA;
    padding: 120px 8% 35px;
    font-family: Georgia, serif;
}

.contact-label {
    color: #D6B978;
    font-family: Arial, sans-serif;
    font-size: 11px;
    letter-spacing: 4px;
    margin-bottom: 25px;
}

.contact-section h2 {
    color: #F1E8D5;
    font-size: clamp(35px, 5vw, 65px);
    font-weight: 400;
    line-height: 1.2;
    margin-bottom: 25px;
}

.contact-section h2 span {
    color: #D6B978;
}

.contact-description {
    color: #A8ADB5;
    font-family: Arial, sans-serif;
    font-size: 14px;
    line-height: 1.9;
    max-width: 570px;
}

.contact-links {
    display: flex;
    gap: 20px;
    margin-top: 45px;
    flex-wrap: wrap;
}

.contact-button {
    display: flex;
    align-items: center;
    gap: 35px;
    padding: 20px 25px;
    min-width: 210px;
    border: 1px solid #51462F;
    color: #F1E8D5 !important;
    text-decoration: none !important;
    font-family: Arial, sans-serif;
    font-size: 14px;
    transition: 0.3s ease;
}

.contact-button span {
    color: #D6B978;
    font-size: 11px;
}

.contact-button:hover {
    background: #D6B978;
    color: #0B0D10 !important;
    border-color: #D6B978;
    transform: translateY(-4px);
}

.contact-button:hover span {
    color: #0B0D10;
}

.contact-bottom {
    border-top: 1px solid #34383D;
    margin-top: 110px;
    padding-top: 25px;
    display: flex;
    justify-content: space-between;
    gap: 15px;
    flex-wrap: wrap;
    color: #858B94;
    font-family: Arial, sans-serif;
    font-size: 10px;
    letter-spacing: 2px;
}

@media (max-width: 600px) {
    .contact-section {
        padding: 80px 6% 25px;
    }

    .contact-links {
        flex-direction: column;
    }

    .contact-button {
        width: 100%;
    }

    .contact-bottom {
        margin-top: 70px;
    }
}
</style>
""")

st.html("""
<style>

/* Keep section headings visible below the fixed navbar */
.pipeline-section,
.research-section,
.credentials-section,
.activities-section,
.contact-section {
    scroll-margin-top: 100px;
}
/* Improve navigation on smaller screens */
@media (max-width: 750px) {

    .main-navigation {
        align-items: center;
        padding: 12px 5%;
    }

    .nav-links {
        display: flex;
        flex-wrap: nowrap;
        overflow-x: auto;
        white-space: nowrap;
        max-width: 85%;
        gap: 16px;
        padding: 5px 0;
        scrollbar-width: none;
    }

    .nav-links::-webkit-scrollbar {
        display: none;
    }

    .nav-links a {
        font-size: 11px;
    }

}

/* Consistent scrolling position */
html {
    scroll-behavior: smooth;
    scroll-padding-top: 90px;
}

</style>
""")

st.html("""
<div id="cursorGlow"></div>

<style>
#cursorGlow {
    position: fixed;
    width: 380px;
    height: 380px;
    border-radius: 50%;
    pointer-events: none;
    z-index: 99999;
    background: radial-gradient(
        circle,
        rgba(214,185,120,0.10) 0%,
        rgba(214,185,120,0.045) 30%,
        transparent 70%
    );
    transform: translate(-50%, -50%);
    left: -500px;
    top: -500px;
    transition: opacity 0.25s ease;
}

@media (hover: none) {
    #cursorGlow {
        display: none;
    }
}
</style>

<script>
(function () {

    const glow = document.getElementById("cursorGlow");

    if (!glow) return;

    document.addEventListener("mousemove", function(event) {
        glow.style.left = event.clientX + "px";
        glow.style.top = event.clientY + "px";
    });

})();
</script>
""", unsafe_allow_javascript=True)



