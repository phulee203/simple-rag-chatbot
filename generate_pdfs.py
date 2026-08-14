import os
from fpdf import FPDF

def create_pdf(title, filename, paragraphs):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("helvetica", "B", 16)
    pdf.cell(0, 10, title, ln=True, align='C')
    pdf.ln(10)
    
    # Body
    pdf.set_font("helvetica", size=12)
    for p in paragraphs:
        pdf.multi_cell(0, 10, p)
        pdf.ln(5)
        
    pdf.output(filename)

article1_title = "Quantum Computing: A New Era of Technology"
article1_paragraphs = [
    "Quantum computing is rapidly emerging as one of the most transformative technologies of the 21st century. Unlike classical computers, which use bits to process information in states of 0 or 1, quantum computers use quantum bits or 'qubits.' Qubits can exist in multiple states simultaneously, thanks to a property known as superposition. This allows quantum computers to perform complex calculations at unprecedented speeds.",
    "Another key principle is entanglement, where qubits become interconnected such that the state of one qubit instantly influences the state of another, regardless of distance. These capabilities make quantum computers exceptionally well-suited for solving problems that are currently intractable for classical machines.",
    "Potential applications span various fields. In medicine, quantum computing could accelerate drug discovery by accurately simulating molecular structures and interactions. In finance, it could optimize trading strategies and risk management. Furthermore, cryptography will undergo a massive shift, as quantum machines could easily break current encryption standards, necessitating the development of quantum-resistant algorithms.",
    "Despite the immense potential, significant challenges remain. Quantum systems are highly sensitive to environmental noise, requiring extreme cooling and precise control to maintain stability. Researchers are actively working on error correction techniques to make these systems more robust. As technology advances, quantum computing promises to redefine the boundaries of what is computationally possible."
]

article2_title = "Sustainable Energy: The Path to a Greener Future"
article2_paragraphs = [
    "The global transition toward sustainable energy is no longer just an environmental imperative; it is an economic and social necessity. With the detrimental effects of climate change becoming increasingly apparent, the shift away from fossil fuels to renewable energy sources has accelerated worldwide.",
    "Solar and wind power are currently leading the charge. Technological advancements have significantly reduced the costs of solar panels and wind turbines, making them competitive with traditional energy sources. In many regions, renewable energy is now the cheapest form of new electricity generation. Moreover, innovations in energy storage, particularly lithium-ion batteries, have mitigated the issue of intermittency, ensuring a reliable power supply even when the sun isn't shining or the wind isn't blowing.",
    "Beyond solar and wind, other sustainable sources like hydropower, geothermal, and biomass are playing crucial roles in diversifying the energy mix. Green hydrogen is also emerging as a promising solution for decarbonizing heavy industries and transportation sectors that are difficult to electrify.",
    "However, the transition is not without obstacles. Upgrading aging grid infrastructure to handle decentralized renewable energy inputs requires massive investment. Additionally, policy frameworks and international cooperation must be strengthened to facilitate the global shift. Embracing sustainable energy is a collective journey that promises a cleaner environment, enhanced energy security, and sustainable economic growth for future generations."
]

os.makedirs("papers", exist_ok=True)
create_pdf(article1_title, "papers/Article1_Quantum_Computing.pdf", article1_paragraphs)
create_pdf(article2_title, "papers/Article2_Sustainable_Energy.pdf", article2_paragraphs)
print("PDFs generated successfully.")
