"""
Script to generate demo datasets for the platform:
- facilities.json: 500+ facilities centered around cities from locations.json
- schemes.json: 150+ detailed schemes across Agriculture, Manufacturing, and Services
"""

import json
import os
import random

# Load locations
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOCATIONS_PATH = os.path.join(BASE_DIR, "locations.json")
FACILITIES_PATH = os.path.join(BASE_DIR, "facilities.json")
SCHEMES_PATH = os.path.join(BASE_DIR, "schemes.json")

# Ensure locations exist
with open(LOCATIONS_PATH, "r") as f:
    locations_data = json.load(f)
cities = locations_data["locations"]


def generate_facilities():
    facility_types = [
        "Market", "Bank", "Warehouse", "Government Office", "Training Center"
    ]
    facilities = []

    # Map facility types to specific names
    names_mapping = {
        "Market": ["APMC Mandi", "Agri Market", "Wholesale Plaza", "Trade Bazaar", "Retail Hub"],
        "Bank": ["State Bank of India", "NABARD Branch", "Canara Bank", "HDFC Bank", "Cooperative Bank"],
        "Warehouse": ["Central Warehouse", "Cold Storage facility", "FCI Godown", "Supply Depot", "Agri-Storehouse"],
        "Government Office": ["District Agri Office", "DIC Office", "Panchayat Samiti", "Revenue Department", "Sub-Registrar Office"],
        "Training Center": ["KVK Center", "Skill India Hub", "RSETI Training", "MSME Center", "Dairy Farm Institute"]
    }

    # Generate 5-6 facilities for each of our 100+ cities to get ~550 resources
    facility_id = 1
    for city in cities:
        city_name = city["city"]
        state_name = city["state"]
        lat = city["latitude"]
        lon = city["longitude"]

        # Generate each facility type at least once per city (plus some random ones)
        for f_type in facility_types:
            # Add small random offsets (approx 1-15 km)
            offset_lat = random.uniform(-0.13, 0.13)
            offset_lon = random.uniform(-0.13, 0.13)

            name = f"{city_name} {random.choice(names_mapping[f_type])} #{random.randint(10, 99)}"

            facilities.append({
                "id": f"FAC{facility_id:04d}",
                "name": name,
                "type": f_type,
                "city": city_name,
                "state": state_name,
                "latitude": round(lat + offset_lat, 4),
                "longitude": round(lon + offset_lon, 4)
            })
            facility_id += 1

    with open(FACILITIES_PATH, "w") as f:
        json.dump({"facilities": facilities}, f, indent=2)

    print(f"Generated {len(facilities)} facilities.")


def generate_schemes():
    categories = ["Agriculture", "Manufacturing", "Services", "Dairy", "Food Processing", "Retail", "Logistics"]
    states = list(set([c["state"] for c in cities])) + ["Central"]

    # Template data for scheme generation
    scheme_templates = {
        "Agriculture": [
            ("PM-KISAN Subsidized Micro-Irrigation Scheme", "Modern drip and sprinkler irrigation installations.", "Financial subsidy of 55% for small farmers and 45% for other farmers.", 50000, 1000000),
            ("Rashtriya Krishi Vikas Yojana (RKVY)", "Holistic development of agriculture and allied sectors.", "Subsidies for seed procurement, storage, and modern agri-equipment.", 200000, 5000000),
            ("Sub-Mission on Agricultural Mechanization (SMAM)", "Promotes land preparation, sowing, and harvesting equipment.", "40% to 50% subsidy on purchase of custom hiring equipment.", 100000, 2500000),
            ("Paramparagat Krishi Vikas Yojana (PKVY)", "Support for organic farming groups and soil health management.", "Financial assistance of ₹50,000 per hectare for cluster conversion.", 150000, 1500000),
            ("Agri-Clinics and Agri-Business Centres (ACABC)", "Establishment of agricultural services and clinics by graduates.", "36% composite subsidy for general category, 44% for SC/ST and women.", 500000, 10000000),
            ("Soil Health Card Scheme Assisted Farming", "Farming based on systematic soil nutritive analysis.", "Subsidy for nutrient application and localized fertilizers.", 25000, 500000),
            ("National Horticulture Mission (NHM)", "Promoting high-value horticulture crop cultivation.", "Up to 50% subsidy for setting up orchards, nurseries, and greenhouses.", 300000, 15000000),
            ("Integrated Scheme for Agricultural Marketing (ISAM)", "Creating infrastructure for agricultural marketing and storage.", "Credit-linked back-ended subsidy of 25% to 33.33% on capital cost.", 1000000, 50000000)
        ],
        "Dairy": [
            ("Dairy Entrepreneurship Development Scheme (DEDS)", "Setting up modern dairy farms, milk processing and product storage.", "Back-ended capital subsidy of 25% for general, 33.33% for SC/ST.", 200000, 6000000),
            ("National Programme for Dairy Development (NPDD)", "Creation and strengthening of infrastructure for milk production.", "Quality test kits, chilling centers, and procurement infrastructure support.", 1000000, 100000000),
            ("Animal Husbandry Infrastructure Development Fund (AHIDF)", "Establishment of milk processing units and animal feed plants.", "3% interest subvention on bank loans and credit guarantee up to 75%.", 5000000, 500000000),
            ("Rashtriya Gokul Mission (RGM)", "Genomic selection and development of indigenous bovine breeds.", "Subsidy on semen doses and embryo transfer technology setups.", 500000, 20000000),
            ("National Livestock Mission - Breed Development", "Entrepreneurship in poultry, sheep, goat, and piggery.", "50% capital subsidy on establishing elite breeding farms.", 1000000, 50000000)
        ],
        "Manufacturing": [
            ("PMEGP Manufacturing Sector Scheme", "Credit-linked subsidy program for setting up new micro-enterprises.", "15% to 35% subsidy on project costs (up to ₹50 Lakhs limit).", 100000, 5000000),
            ("SIDBI Make in India Loan for Enterprises (SMILE)", "Soft loan in the nature of quasi-equity and term loans.", "Competitive interest rates with repayment holidays up to 36 months.", 1000000, 25000000),
            ("CLCSS for Technology Upgradation", "Credit Linked Capital Subsidy Scheme for technological upgrade.", "15% capital subsidy for induction of well-established technologies.", 500000, 10000000),
            ("MSME Cluster Development Programme (MSE-CDP)", "Improving capacity and technology in enterprise clusters.", "Grant assistance for common facility centers up to 70% to 90%.", 2000000, 200000000),
            ("Production Linked Incentive (PLI) for Micro Electronics", "Boosting domestic manufacturing of electronic components.", "Incentive of 4% to 6% on incremental sales over the base year.", 5000000, 50000000),
            ("Special Credit Linked Capital Subsidy for SC/ST", "Technology upgrade funding for SC/ST-owned manufacturing units.", "25% capital subsidy on institutional loans for machinery purchase.", 200000, 10000000),
            ("Scheme for Promotion of MSME in Northeast", "Enhanced support to industrial setups in mountain/NE areas.", "90% capital grant for setting up infrastructure and tools.", 500000, 50000000)
        ],
        "Services": [
            ("PMEGP Service Sector Scheme", "Credit-linked subsidy program for setting up service industry setups.", "15% to 35% subsidy on project costs (up to ₹20 Lakhs limit).", 50000, 2000000),
            ("Stand-Up India Service Scheme", "Promotes entrepreneurship among women and SC/ST communities.", "Bank loans between ₹10 lakh and ₹1 crore covering 75% of setup.", 1000000, 10000000),
            ("Mudra Loan Shishu Scheme", "Collateral-free start-up loans for micro enterprises and services.", "Easy financing at subsidized rates with flexible repayment terms.", 10000, 50000),
            ("Mudra Loan Kishor Scheme", "Mid-range business expansion loans for established services.", "Loans from ₹50,001 up to ₹5,00,000 for equipment/capital.", 50000, 500000),
            ("Mudra Loan Tarun Scheme", "Growth loans for service operations scaling up their business.", "Loans from ₹5,00,001 up to ₹10,00,000 mapped to low interest.", 500000, 1000000),
            ("Service Exports from India Scheme (SEIS)", "Incentives for service providers exporting services globally.", "Duty credit scrips of 3% to 7% on net foreign exchange earned.", 2000000, 50000000),
            ("Self-Employment Lending Scheme (NMFDC)", "Loans for minority community entrepreneurs wishing to start service setups.", "Up to 90% financing at low interest rates of 6% p.a.", 50000, 1000000)
        ],
        "Food Processing": [
            ("PM Formalisation of Micro Food Processing Enterprises (PMFME)", "Support for upscaling micro food processors, groups and FPOs.", "35% credit-linked capital subsidy up to maximum of ₹10 Lakhs.", 100000, 5000000),
            ("PM Kisan Sampada Yojana - Cold Chain Unit", "Creating integrated cold chain and preservation infrastructure.", "35% to 50% storage equipment grants for setting up chilling nodes.", 2000000, 100000000),
            ("Creation/Expansion of Food Processing & Preservation (CEFPPC)", "Modernization of existing units and creation of processing lines.", "35% grant-in-aid of eligible project cost in general areas.", 1000000, 50000000),
            ("Operation Greens - Short Term Intervention", "Value chain development for perishable fruits and vegetables.", "50% transportation and storage subsidy during peak harvests.", 500000, 10000000)
        ],
        "Retail": [
            ("Pradhan Mantri Bhartiya Janaushadhi Pariyojana (PMBJP)", "Setting up generic medicine retail outlets with government support.", "Assistance up to ₹5.00 Lakh to covers setup and computer expenses.", 100000, 1000000),
            ("Mudra Loan for Retail Shops", "Working capital and store renovation credit.", "Collateral-free overdraft and term loans up to 10 Lakhs.", 50000, 1000000),
            ("Cooperative Retail Network Scheme", "Affordable consumer goods distribution networks under state support.", "Subsidized inventory procurement credit and space setup grants.", 200000, 5000000)
        ],
        "Logistics": [
            ("Multi-Modal Logistics Parks Support Scheme", "Development of logistics parks and warehouse clusters.", "Subsidy on warehousing equipment, land lease and road links.", 10000000, 1000000000),
            ("Scheme for Cold Chain Development", "Logistics transport support with refrigerated vans and reefer trucks.", "Subsidy of 50% on cost of purchase of customized cooling vehicles.", 1000000, 20000000),
            ("Gramin Bhandaran Yojana", "Construction of scientific godowns in rural areas.", "25% to 33.33% institutional subsidy on capital cost of storage.", 500000, 10000000)
        ]
    }

    schemes = []
    scheme_idx = 1

    # Loop to generate dynamic but realistic schemes
    # We want at least 150+ schemes. Let's create multiple variations per category and state
    for category in categories:
        templates = scheme_templates[category]
        for name, desc, benefits, inv_min, inv_max in templates:
            # Add one Central scheme
            schemes.append({
                "id": f"SCH{scheme_idx:04d}",
                "name": f"National {name}",
                "category": category,
                "state": "Central",
                "description": f"All-India central government program. {desc}",
                "benefits": benefits,
                "investment_min": float(inv_min),
                "investment_max": float(inv_max)
            })
            scheme_idx += 1

            # Add state-specific schemes for 2-3 key states per scheme to reach 150+ total
            num_states_to_add = min(2, len([s for s in states if s != "Central"]))
            target_states = random.sample([s for s in states if s != "Central"], num_states_to_add)

            for st in target_states:
                # Add variant
                name_variant = f"{st} State {name.replace('Scheme', '')} Initiative"
                desc_variant = f"State-funded program specific to {st}. {desc}"
                # Slight modification to investment range
                state_factor = random.uniform(0.8, 1.2)
                adj_min = round(inv_min * state_factor / 10000) * 10000
                adj_max = round(inv_max * state_factor / 100000) * 100000

                schemes.append({
                    "id": f"SCH{scheme_idx:04d}",
                    "name": name_variant,
                    "category": category,
                    "state": st,
                    "description": desc_variant,
                    "benefits": f"{st} State supplement: {benefits}",
                    "investment_min": float(max(10000, adj_min)),
                    "investment_max": float(adj_max)
                })
                scheme_idx += 1

    # Safeguard to ensure we have indeed 150+ schemes
    while len(schemes) < 155:
        cat = random.choice(categories)
        st = random.choice([s for s in states if s != "Central"])
        templates_for_cat = scheme_templates.get(cat, scheme_templates["Agriculture"])
        name, desc, benefits, inv_min, inv_max = random.choice(templates_for_cat)
        schemes.append({
            "id": f"SCH{scheme_idx:04d}",
            "name": f"{st} {cat} Promotion Scheme #{random.randint(100, 999)}",
            "category": cat,
            "state": st,
            "description": f"Specialized state program for {cat} in {st} region.",
            "benefits": f"Direct grants up to {random.randint(20,50)}% of investment cost.",
            "investment_min": float(inv_min),
            "investment_max": float(inv_max)
        })
        scheme_idx += 1

    with open(SCHEMES_PATH, "w") as f:
        json.dump({"schemes": schemes}, f, indent=2)

    print(f"Generated {len(schemes)} schemes.")


if __name__ == "__main__":
    generate_facilities()
    generate_schemes()
