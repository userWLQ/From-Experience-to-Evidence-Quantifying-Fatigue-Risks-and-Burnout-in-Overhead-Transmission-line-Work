#!/usr/bin/env python
# -*- coding: utf-8 -*-

import re
from collections import defaultdict

def process_questionnaire(matrix_file, answer_file, info_dict, prefix):
    """
    Process a single questionnaire:
    - matrix_file: transformation matrix file (e.g., matrix_health.txt)
    - answer_file: user answer file (e.g., risk_Health Questionnaire.txt)
    - info_dict: user info dictionary {user_id: full info line}
    - prefix: output file prefix (e.g., 'health')
    """
    # Read transformation matrix
    trans = defaultdict(dict)
    expect = {}
    var = {}
    p1 = {}
    p2 = {}

    with open(matrix_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split('\t')
            if len(parts) < 6:
                continue
            question = parts[0]
            matrix_vals = [float(x) for x in parts[1].split(',') if x]
            num_options = len(matrix_vals)
            trans[question][0] = num_options  # store number of options
            for i, val in enumerate(matrix_vals):
                trans[question][i+1] = val  # option indices start from 1
            expect[question] = float(parts[2])
            var[question] = float(parts[3])
            p1[question] = float(parts[4])
            p2[question] = float(parts[5])

    # Calculate user scores and write to temporary result file
    comp = {}  # user score dictionary
    result_temp_file = f"result_temp_{prefix}.txt"
    with open(answer_file, "r", encoding="utf-8") as risk_file, \
         open(result_temp_file, "w", encoding="utf-8") as result_file:
        for line in risk_file:
            line = line.strip()
            if not line:
                continue
            parts = re.split(r'\s+', line)
            if len(parts) < 2:
                continue
            user_id = parts[0]
            total_score = 0.0
            for i in range(1, len(parts)):
                question = str(i)
                if question not in trans:
                    continue
                try:
                    option = int(parts[i])
                    num_options = trans[question].get(0, 0)
                    trans_value = trans[question].get(option, 0.0)
                    temp = round(option * trans_value)
                    part1 = 0.8 * (temp + num_options - p1[question])
                    part2 = 0.2 * (temp + num_options - p2[question])
                    question_score = part1 + part2 + num_options
                    total_score += question_score
                except (ValueError, KeyError):
                    continue
            comp[user_id] = total_score
            result_file.write(f"{user_id}\t{total_score:.4f}\n")

    # Sort by score descending and output top 601 to ranking file
    sorted_users = sorted(comp.items(), key=lambda x: x[1], reverse=True)
    rank_file_name = f"Rank_for_age_{prefix}.txt"
    with open(rank_file_name, "w", encoding="utf-8") as f:
        for user_id, score in sorted_users[:601]:
            user_info = info_dict.get(user_id, "")
            if user_info:
                f.write(f"{score:.4f}\t{user_info}\n")
            else:
                # If user not in info, write only score (but generally it exists)
                f.write(f"{score:.4f}\n")

    # Extract features of high scorers (score > 130) from ranking file and write to boxplot files
    # age -> boxplot_{prefix}_age.txt
    # work experience -> boxplot_{prefix}_workstart.txt
    # time in position -> boxplot_{prefix}_timeinpos.txt
    # education level -> boxplot_{prefix}_degree.txt
    with open(rank_file_name, "r", encoding="utf-8") as rank_file, \
         open(f"boxplot_{prefix}_age.txt", "w", encoding="utf-8") as age_file, \
         open(f"boxplot_{prefix}_workstart.txt", "w", encoding="utf-8") as work_file, \
         open(f"boxplot_{prefix}_timeinpos.txt", "w", encoding="utf-8") as time_file, \
         open(f"boxplot_{prefix}_degree.txt", "w", encoding="utf-8") as degree_file:

        for line in rank_file:
            line = line.strip()
            if not line:
                continue
            parts = line.split('\t')
            if len(parts) < 15:  # ensure enough columns (score + info columns)
                continue
            try:
                score = float(parts[0])
                if score <= 130:
                    continue

                # age (assumed to be in column 10, index 9)
                age_field = parts[9]
                age_parts = age_field.split('年')
                if age_parts and age_parts[0].isdigit():
                    age = int(age_parts[0])
                    if age > 0:
                        age_file.write(f"{age} ")

                # work experience (assumed to be in column 14, index 13)
                work_field = parts[13]
                work = int(work_field)
                if work > 0:
                    work_file.write(f"{work} ")

                # time in position (assumed to be in column 15, index 14)
                time_field = parts[14]
                time_val = int(time_field)
                if time_val > 0:
                    time_file.write(f"{time_val} ")

                # education level (assumed to be in column 12, index 11)
                degree_field = parts[11]
                degree = int(degree_field)
                if degree > 0:
                    degree_file.write(f"{degree} ")

            except (ValueError, IndexError):
                continue

    print(f"Finished processing questionnaire {prefix}, result files generated.")

def main():
    # Read user info file (shared across all questionnaires)
    info = {}
    with open("info_processed.txt", "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split('\t')
            if parts:
                user_id = parts[0]
                info[user_id] = line

    # Define parameters for the two questionnaires (General Health removed)
    questionnaires = [
        {
            "matrix": "matrix_mental.txt",
            "answer": "risk_Mental Health Questionnaire.txt",
            "prefix": "Mental Health"
        },
        {
            "matrix": "matrix_occupational.txt",
            "answer": "risk_Occupational Psychology Questionnaire.txt",
            "prefix": "Occupational Psychology"
        }
    ]

    for q in questionnaires:
        process_questionnaire(q["matrix"], q["answer"], info, q["prefix"])

if __name__ == "__main__":
    main()