import pandas as pd
import os
import json
import shutil

# Load competencies
df = pd.read_excel('cleaned_competencies.xlsx')
competencies = df[['Competency Code', 'Competency Statement']].to_dict('records')

# Dictionary for real content for batches of 5 (expand to all)
real_content_dict = {
    "CM1.1": {
        "intro": "Public health is a multidisciplinary field aimed at improving the health of populations through various interventions, policies, and strategies.",
        "content": "Public Health Definition: According to WHO, public health is 'the science and art of preventing disease, prolonging life, and promoting health through organized efforts of society.' It encompasses domains like epidemiology, environmental health, health policy, and global health. In India, public health is constitutioned under the DPSP (Directive Principles for State Policy). Historical milestones include the Bhore Committee (1946). Key functions: disease prevention, vaccination, health promotion via NACO, NVBDCP. References: Park's Textbook (27th ed.), WHO Constitution.",
        "refs": "WHO, Park, Gupta CEB"
    },
    "CM1.2": {
        "intro": "Holistic health views health as encompassing multiple dimensions beyond physical well-being.",
        "content": "Holistic Health: Includes physical, mental, social, spiritual, and environmental aspects. Spiritual health in Ayurveda context for India. Relativeness: Health varies by culture, age, gender (NMH data shows disparities). Determinants: Social (poverty), environmental (pollution), genetic. References: WHO determinants, Park's eq.",
        "refs": "Park, WHO Global Strategy"
    },
    "CM1.3": {
        "intro": "The agent, host, and environment triad is fundamental to understanding disease causation.",
        "content": "Agent-Host-Environment: Agent (pathogen), Host (individual immunity), Environment (sanitation). Multifactorial etiology e.g., for malnutrition (social + biological). Applications in India: NFHS data, moistal NFHS-5 shows multifactorial lags. References: Park, Gordis epidemiology.",
        "refs": "Park, Gordis"
    },
    "CM1.4": {
        "intro": "The natural history of disease illustrates the progression from onset to recovery or death.",
        "content": "Natural History: Prepathogenesis (predisposing factors), pathogenesis (clinical stages), resolution. Applications in India: CVD prevention stages per ICDHSCP. Interventions at primary, secondary, tertiary levels (preventive medicine). References: Park, Blair rows infectious disease.",
        "refs": "Park, Blair"
    },
    "CM1.5": {
        "intro": "Preventive interventions are structured along three levels to optimize health outcomes.",
        "content": "Levels of Prevention: Primary (vaccination, health education), Secondary (screening e.g., MMS for PM), Tertiary (rehabilitation for TB). Indian programs: NPCDCS, Arogya Setu for/PP1. Evidence from NHM shows reduced mortality. References: Park, WHO levels of prevention.",
        "refs": "Park, WHO levels of prevention."
    }
}

# Function to update content for selected batch
def update_content_for_batch(batch_competencies):
    for code in batch_competencies:
        if code in real_content_dict:
            folder = code.replace('.', '')
            chapter_file = os.path.join(folder, 'chapters', 'detailed_chapter.md')
            if os.path.exists(chapter_file):
                template = f"""# {competencies[[comp['Competency Code'] for comp in competencies].index(code)]['Competency Statement']}

**Author: Dr Siddalingaiah H S, Professor, Community Medicine, Shridevi Institute of Medical Sciences and Research Hospital, Tumkur, hssling@yahoo.com, 8941087719**

## Introduction
{real_content_dict[code]['intro']}

## Detailed Content
{real_content_dict[code]['content']}

## Visual Assets
- Diagrams and charts

## References
{real_content_dict[code]['refs']}

**Author: Dr Siddalingaiah H S**
"""
                with open(chapter_file, 'w', encoding='utf-8') as f:
                    f.write(template)
                print(f"Updated real content for {code}")

# Update for first 5
update_content_for_batch(["CM1.1", "CM1.2", "CM1.3", "CM1.4", "CM1.5"])

print("Real content updated for batch 1 (CM1.1 to CM1.5)")
