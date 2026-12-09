from sqlmodel import Session, select
from ..core.dep import engine
from ..models.tables import SubTopics, MCQ


MCQS = [
    # AExE0101-01 — Ohm's law
    {
        "subtopic_code": "AExE0101-01",
        "question": "According to Ohm's law, the current flowing through a conductor is directly proportional to which quantity, provided its physical conditions remain constant?",
        "option_a": "Resistance",
        "option_b": "Potential difference across the conductor",
        "option_c": "Length of the conductor",
        "option_d": "Cross-sectional area of the conductor",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-01",
        "question": r"A resistor of \(20\,\Omega\) is connected across a \(100\,V\) DC supply. What current flows through the resistor?",
        "option_a": r"\(2\,A\)",
        "option_b": r"\(4\,A\)",
        "option_c": r"\(5\,A\)",
        "option_d": r"\(10\,A\)",
        "answer": "C",
        "explanation": r"Using Ohm's law, \(I = \frac{V}{R}\). Substituting, \(I = \frac{100}{20} = 5\,A\).",
    },
    {
        "subtopic_code": "AExE0101-01",
        "question": r"The resistance of a uniform conductor is given by \(R = \rho \frac{L}{A}\). If its length is doubled and its cross-sectional area is halved, its new resistance becomes:",
        "option_a": r"\(2R\)",
        "option_b": r"\(3R\)",
        "option_c": r"\(4R\)",
        "option_d": r"\(\frac{R}{4}\)",
        "answer": "C",
        "explanation": r"Since \(R = \rho\frac{L}{A}\), the new resistance is \(R' = \rho\frac{2L}{A/2} = 4\rho\frac{L}{A} = 4R\).",
    },
    {
        "subtopic_code": "AExE0101-01",
        "question": "Which of the following statements correctly describes the temperature dependence of resistance in a typical metallic conductor?",
        "option_a": "Resistance generally decreases with increasing temperature.",
        "option_b": "Resistance remains constant at all temperatures.",
        "option_c": "Resistance becomes zero at room temperature.",
        "option_d": "Resistance generally increases with increasing temperature.",
        "answer": "D",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-01",
        "question": "A conductor obeys Ohm's law when its voltage-current characteristic is:",
        "option_a": "A straight line passing through the origin",
        "option_b": "A parabola passing through the origin",
        "option_c": "A circle centered at the origin",
        "option_d": "An exponential curve",
        "answer": "A",
        "explanation": "",
    },
    # AExE0101-02 — Voltage, current, power and energy
    {
        "subtopic_code": "AExE0101-02",
        "question": "Electric current is defined as the rate of flow of:",
        "option_a": "Energy",
        "option_b": "Electric charge",
        "option_c": "Power",
        "option_d": "Resistance",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-02",
        "question": r"A charge of \(60\,C\) passes through a conductor in \(5\,s\). What is the current flowing through the conductor?",
        "option_a": r"\(5\,A\)",
        "option_b": r"\(10\,A\)",
        "option_c": r"\(12\,A\)",
        "option_d": r"\(15\,A\)",
        "answer": "C",
        "explanation": r"Current is given by \(I = \frac{Q}{t}\). Substituting, \(I = \frac{60}{5} = 12\,A\).",
    },
    {
        "subtopic_code": "AExE0101-02",
        "question": "Which of the following expressions represents electrical power consumed by a DC resistive load?",
        "option_a": r"\(P = VI\)",
        "option_b": r"\(P = \frac{V}{I}\)",
        "option_c": r"\(P = \frac{I}{V}\)",
        "option_d": r"\(P = V + I\)",
        "answer": "A",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-02",
        "question": r"An electrical appliance rated at \(500\,W\) operates continuously for \(4\) hours. How much electrical energy does it consume?",
        "option_a": r"\(0.5\,kWh\)",
        "option_b": r"\(1\,kWh\)",
        "option_c": r"\(4\,kWh\)",
        "option_d": r"\(2\,kWh\)",
        "answer": "D",
        "explanation": r"Energy consumed is \(E = P \times t\). Converting power, \(500\,W = 0.5\,kW\). Therefore, \(E = 0.5 \times 4 = 2\,kWh\).",
    },
    {
        "subtopic_code": "AExE0101-02",
        "question": "The potential difference between two points in an electric circuit is defined as:",
        "option_a": "Charge flowing per unit time",
        "option_b": "Work done per unit charge",
        "option_c": "Energy consumed per unit time",
        "option_d": "Resistance per unit length",
        "answer": "B",
        "explanation": "",
    },
    # AExE0101-03 — Conducting and insulating materials
    {
        "subtopic_code": "AExE0101-03",
        "question": "Which of the following materials is commonly used as an electrical conductor?",
        "option_a": "Rubber",
        "option_b": "Glass",
        "option_c": "Copper",
        "option_d": "Mica",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-03",
        "question": "Which property of a material indicates its opposition to the flow of electric current?",
        "option_a": "Resistivity",
        "option_b": "Conductivity",
        "option_c": "Permittivity",
        "option_d": "Permeability",
        "answer": "A",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-03",
        "question": "Which of the following materials is widely used as an electrical insulating material in high-voltage equipment?",
        "option_a": "Aluminium",
        "option_b": "Copper",
        "option_c": "Silver",
        "option_d": "Porcelain",
        "answer": "D",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-03",
        "question": "The reciprocal of electrical resistivity is known as:",
        "option_a": "Resistance",
        "option_b": "Conductivity",
        "option_c": "Capacitance",
        "option_d": "Inductance",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-03",
        "question": "Which of the following characteristics makes a material suitable for use as an electrical insulator?",
        "option_a": "High electrical conductivity",
        "option_b": "Low dielectric strength",
        "option_c": "High electrical resistivity",
        "option_d": "High free-electron concentration",
        "answer": "C",
        "explanation": "",
    },
    # AExE0101-04 — Series and parallel electric circuits
    {
        "subtopic_code": "AExE0101-04",
        "question": "In a series combination of resistors, which electrical quantity remains the same through every resistor?",
        "option_a": "Voltage",
        "option_b": "Current",
        "option_c": "Power",
        "option_d": "Resistance",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-04",
        "question": r"Three resistors of \(4\,\Omega\), \(6\,\Omega\), and \(10\,\Omega\) are connected in series. What is their equivalent resistance?",
        "option_a": r"\(10\,\Omega\)",
        "option_b": r"\(16\,\Omega\)",
        "option_c": r"\(24\,\Omega\)",
        "option_d": r"\(20\,\Omega\)",
        "answer": "D",
        "explanation": r"For series resistors, \(R_{eq} = R_1 + R_2 + R_3\). Therefore, \(R_{eq} = 4 + 6 + 10 = 20\,\Omega\).",
    },
    {
        "subtopic_code": "AExE0101-04",
        "question": r"Two resistors of \(6\,\Omega\) and \(3\,\Omega\) are connected in parallel. What is their equivalent resistance?",
        "option_a": r"\(2\,\Omega\)",
        "option_b": r"\(3\,\Omega\)",
        "option_c": r"\(4\,\Omega\)",
        "option_d": r"\(9\,\Omega\)",
        "answer": "A",
        "explanation": r"For two parallel resistors, \(R_{eq} = \frac{R_1R_2}{R_1+R_2}\). Substituting, \(R_{eq} = \frac{6\times3}{6+3} = \frac{18}{9} = 2\,\Omega\).",
    },
    {
        "subtopic_code": "AExE0101-04",
        "question": "In a parallel combination of resistors, the voltage across each resistor is:",
        "option_a": "Different and proportional to resistance",
        "option_b": "Zero",
        "option_c": "The same",
        "option_d": "Inversely proportional to current",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-04",
        "question": r"Two resistors of \(4\,\Omega\) and \(12\,\Omega\) are connected in parallel across a \(24\,V\) supply. What is the total current drawn from the supply?",
        "option_a": r"\(2\,A\)",
        "option_b": r"\(4\,A\)",
        "option_c": r"\(6\,A\)",
        "option_d": r"\(8\,A\)",
        "answer": "D",
        "explanation": r"Equivalent resistance is \(R_{eq} = \frac{4\times12}{4+12} = 3\,\Omega\). Using Ohm's law, \(I = \frac{V}{R_{eq}} = \frac{24}{3} = 8\,A\).",
    },
    # AExE0101-05 — Star-delta and delta-star conversion
    {
        "subtopic_code": "AExE0101-05",
        "question": "A star-connected three-terminal resistive network is also commonly known as:",
        "option_a": "Mesh connection",
        "option_b": "Delta connection",
        "option_c": "Y-connection",
        "option_d": "Ring connection",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-05",
        "question": "In a delta-to-star transformation, the resistance connected to a particular terminal is equal to:",
        "option_a": "The sum of all three delta resistances",
        "option_b": "The product of the two adjacent delta resistances divided by the sum of all three delta resistances",
        "option_c": "The product of all three delta resistances divided by their sum",
        "option_d": "The difference between the two adjacent delta resistances",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-05",
        "question": r"Three equal resistors of \(9\,\Omega\) each are connected in delta. What is the resistance of each equivalent star arm?",
        "option_a": r"\(3\,\Omega\)",
        "option_b": r"\(6\,\Omega\)",
        "option_c": r"\(9\,\Omega\)",
        "option_d": r"\(27\,\Omega\)",
        "answer": "A",
        "explanation": r"For delta-to-star conversion, \(R_Y = \frac{R_\Delta R_\Delta}{R_\Delta+R_\Delta+R_\Delta}\). Therefore, \(R_Y = \frac{9\times9}{9+9+9} = \frac{81}{27} = 3\,\Omega\).",
    },
    {
        "subtopic_code": "AExE0101-05",
        "question": r"Three star-connected resistors have values of \(2\,\Omega\), \(3\,\Omega\), and \(6\,\Omega\). What is the value of the delta resistor opposite the \(6\,\Omega\) star arm?",
        "option_a": r"\(6\,\Omega\)",
        "option_b": r"\(9\,\Omega\)",
        "option_c": r"\(12\,\Omega\)",
        "option_d": r"\(18\,\Omega\)",
        "answer": "A",
        "explanation": r"The delta resistance opposite the \(6\,\Omega\) star arm is \(R_\Delta = R_1 + R_2 + \frac{R_1R_2}{R_3}\), where \(R_3 = 6\,\Omega\). Thus, \(R_\Delta = 2 + 3 + \frac{2\times3}{6} = 5 + 1 = 6\,\Omega\).",
    },
    {
        "subtopic_code": "AExE0101-05",
        "question": "Which of the following statements about star-delta transformation is correct?",
        "option_a": "It can be applied only to AC circuits.",
        "option_b": "It changes the external terminal behavior of the network.",
        "option_c": "It is used to simplify networks that cannot be reduced directly using simple series-parallel combinations.",
        "option_d": "It is applicable only to three-phase power systems.",
        "answer": "C",
        "explanation": "",
    },
    # AExE0101-06 — Kirchhoff's laws
    {
        "subtopic_code": "AExE0101-06",
        "question": "Kirchhoff's Current Law (KCL) is based on the principle of conservation of:",
        "option_a": "Energy",
        "option_b": "Charge",
        "option_c": "Momentum",
        "option_d": "Power",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-06",
        "question": r"At a circuit node, currents of \(5\,A\) and \(3\,A\) enter the node, while a current of \(6\,A\) leaves it. What is the remaining outgoing current?",
        "option_a": r"\(2\,A\)",
        "option_b": r"\(3\,A\)",
        "option_c": r"\(4\,A\)",
        "option_d": r"\(8\,A\)",
        "answer": "A",
        "explanation": r"According to KCL, total incoming current equals total outgoing current. Therefore, \(5 + 3 = 6 + I\). Hence, \(I = 8 - 6 = 2\,A\).",
    },
    {
        "subtopic_code": "AExE0101-06",
        "question": "Kirchhoff's Voltage Law (KVL) states that the algebraic sum of all voltages around a closed loop is:",
        "option_a": "Zero",
        "option_b": "Equal to the total resistance",
        "option_c": "Equal to the total current",
        "option_d": "Always positive",
        "answer": "A",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-06",
        "question": r"A closed circuit loop contains a \(24\,V\) source and two voltage drops of \(8\,V\) and \(10\,V\). What is the remaining voltage drop?",
        "option_a": r"\(4\,V\)",
        "option_b": r"\(5\,V\)",
        "option_c": r"\(7\,V\)",
        "option_d": r"\(6\,V\)",
        "answer": "D",
        "explanation": r"Applying KVL, \(24 - 8 - 10 - V = 0\). Therefore, \(V = 24 - 8 - 10 = 6\,V\).",
    },
    {
        "subtopic_code": "AExE0101-06",
        "question": r"At a node, three currents of \(2\,A\), \(4\,A\), and \(5\,A\) enter, while two currents of \(3\,A\) and \(6\,A\) leave. What is the magnitude and direction of the additional current required to satisfy KCL?",
        "option_a": r"\(2\,A\) entering",
        "option_b": r"\(2\,A\) leaving",
        "option_c": r"\(4\,A\) entering",
        "option_d": r"\(4\,A\) leaving",
        "answer": "B",
        "explanation": r"Total entering current is \(2+4+5=11\,A\). Total leaving current is \(3+6=9\,A\). The additional current must be \(11-9=2\,A\) leaving the node.",
    },
    # AExE0101-07 — Linear and non-linear circuits
    {
        "subtopic_code": "AExE0101-07",
        "question": "A circuit is classified as linear if it satisfies which of the following properties?",
        "option_a": "Only the proportionality property",
        "option_b": "Only the additivity property",
        "option_c": "Both homogeneity and additivity properties",
        "option_d": "Neither homogeneity nor additivity",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-07",
        "question": "Which of the following components is generally considered a non-linear circuit element?",
        "option_a": "Fixed resistor",
        "option_b": "Ideal inductor",
        "option_c": "Ideal capacitor",
        "option_d": "Semiconductor diode",
        "answer": "D",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-07",
        "question": "For a linear resistive circuit, if the applied voltage is doubled while all resistances remain unchanged, the current will:",
        "option_a": "Become half",
        "option_b": "Remain unchanged",
        "option_c": "Become double",
        "option_d": "Become four times",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-07",
        "question": "Which of the following devices exhibits a non-linear voltage-current characteristic?",
        "option_a": "Ideal ohmic resistor",
        "option_b": "PN junction diode",
        "option_c": "Ideal fixed inductor",
        "option_d": "Ideal fixed capacitor",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-07",
        "question": "Which statement correctly distinguishes a linear circuit from a non-linear circuit?",
        "option_a": "A linear circuit always contains only resistors.",
        "option_b": "A non-linear circuit cannot contain any energy storage element.",
        "option_c": "A linear circuit must operate only with DC sources.",
        "option_d": "A linear circuit satisfies the superposition principle, whereas a general non-linear circuit does not.",
        "answer": "D",
        "explanation": "",
    },
    # AExE0101-08 — Bilateral and unilateral circuits
    {
        "subtopic_code": "AExE0101-08",
        "question": "A bilateral circuit is one whose characteristics:",
        "option_a": "Remain the same when the direction of current is reversed",
        "option_b": "Change completely when the direction of current is reversed",
        "option_c": "Allow current to flow in only one direction",
        "option_d": "Depend only on the magnitude of voltage",
        "answer": "A",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-08",
        "question": "Which of the following is an example of a bilateral circuit element?",
        "option_a": "PN junction diode",
        "option_b": "SCR",
        "option_c": "Fixed resistor",
        "option_d": "Zener diode",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-08",
        "question": "Which of the following components is generally classified as a unilateral element?",
        "option_a": "Ideal resistor",
        "option_b": "Ideal inductor",
        "option_c": "Ideal capacitor",
        "option_d": "Semiconductor diode",
        "answer": "D",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-08",
        "question": "The voltage-current characteristic of an ideal bilateral resistor is:",
        "option_a": "Different for opposite current directions",
        "option_b": "Symmetrical about the origin",
        "option_c": "Zero only for positive voltage",
        "option_d": "Independent of current direction but nonlinear",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-08",
        "question": "A circuit contains a diode connected in series with a resistor. Which statement best describes the directional behavior of this circuit?",
        "option_a": "It has identical current-voltage characteristics in both directions.",
        "option_b": "It behaves as a bilateral circuit because it contains a resistor.",
        "option_c": "It exhibits unilateral behavior because the diode conducts preferentially in one direction.",
        "option_d": "It allows equal current in both directions under all conditions.",
        "answer": "C",
        "explanation": "",
    },
    # AExE0101-09 — Active and passive circuits
    {
        "subtopic_code": "AExE0101-09",
        "question": "Which of the following is an example of an active circuit element?",
        "option_a": "Resistor",
        "option_b": "Capacitor",
        "option_c": "Inductor",
        "option_d": "Transistor",
        "answer": "D",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-09",
        "question": "Which of the following is generally classified as a passive circuit element?",
        "option_a": "Operational amplifier",
        "option_b": "Resistor",
        "option_c": "Transistor",
        "option_d": "Vacuum tube",
        "answer": "B",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-09",
        "question": "An ideal independent voltage source is classified as an active element because it:",
        "option_a": "Can supply electrical energy to a circuit",
        "option_b": "Always dissipates electrical energy",
        "option_c": "Stores energy only in a magnetic field",
        "option_d": "Has no voltage across its terminals",
        "answer": "A",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-09",
        "question": "Which of the following groups consists entirely of passive circuit elements?",
        "option_a": "Transistor, resistor and capacitor",
        "option_b": "Diode, transistor and inductor",
        "option_c": "Resistor, capacitor and inductor",
        "option_d": "Operational amplifier, resistor and inductor",
        "answer": "C",
        "explanation": "",
    },
    {
        "subtopic_code": "AExE0101-09",
        "question": "Which statement best describes the energy behavior of an ideal passive element?",
        "option_a": "It can generate unlimited electrical energy.",
        "option_b": "It must amplify every applied signal.",
        "option_c": "It always supplies more energy than it receives.",
        "option_d": "It cannot generate net energy; it can dissipate or store and return energy.",
        "answer": "D",
        "explanation": "",
    },
]


def seed_mcqs():
    with Session(engine) as session:
        inserted = 0
        updated = 0
        skipped = 0

        for item in MCQS:
            subtopic = session.exec(
                select(SubTopics).where(
                    SubTopics.subtopic_code == item["subtopic_code"]
                )
            ).first()
            if subtopic is None:
                raise RuntimeError(
                    f"Subtopic {item['subtopic_code']} not found. "
                    "Run seed_subtopics first."
                )

            values = {
                "option_a": item["option_a"],
                "option_b": item["option_b"],
                "option_c": item["option_c"],
                "option_d": item["option_d"],
                "answer": item["answer"],
                "explanation": item["explanation"],
            }

            existing = session.exec(
                select(MCQ).where(
                    MCQ.subtopic_id == subtopic.id,
                    MCQ.question == item["question"],
                )
            ).first()
            if existing is not None:
                if any(getattr(existing, key) != value for key, value in values.items()):
                    for key, value in values.items():
                        setattr(existing, key, value)
                    session.add(existing)
                    updated += 1
                else:
                    skipped += 1
                continue

            session.add(
                MCQ(
                    subtopic_id=subtopic.id,
                    question=item["question"],
                    **values,
                )
            )
            inserted += 1

        session.commit()

    print(
        f"Inserted {inserted} MCQs, updated {updated}, "
        f"skipped {skipped} unchanged"
    )


if __name__ == "__main__":
    seed_mcqs()
