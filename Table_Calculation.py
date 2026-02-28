#!/usr/bin/env python
# -*- coding: utf-8 -*-

import re
from collections import defaultdict

def process_questionnaire(matrix_file, answer_file, info_dict, prefix):
    """
    处理单个问卷：
    - matrix_file: 转换矩阵文件（如 matrix_health.txt）
    - answer_file: 用户答案文件（如 risk_Health Questionnaire.txt）
    - info_dict: 用户信息字典 {user_id: 完整信息行}
    - prefix: 输出文件前缀（如 'health'）
    """
    # 读取转换矩阵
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
            trans[question][0] = num_options  # 存储选项个数
            for i, val in enumerate(matrix_vals):
                trans[question][i+1] = val  # 选项索引从1开始
            expect[question] = float(parts[2])
            var[question] = float(parts[3])
            p1[question] = float(parts[4])
            p2[question] = float(parts[5])

    # 计算用户得分并写入临时结果文件
    comp = {}  # 用户得分字典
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

    # 按得分降序排序并输出前601名到排名文件
    sorted_users = sorted(comp.items(), key=lambda x: x[1], reverse=True)
    rank_file_name = f"Rank_for_age_{prefix}.txt"
    with open(rank_file_name, "w", encoding="utf-8") as f:
        for user_id, score in sorted_users[:601]:
            user_info = info_dict.get(user_id, "")
            if user_info:
                f.write(f"{score:.4f}\t{user_info}\n")
            else:
                # 如果info中没有该用户，只写得分（但一般都有）
                f.write(f"{score:.4f}\n")

    # 从排名文件中提取高分用户（得分>130）的特征，写入boxplot文件
    # 年龄 -> boxplot_{prefix}_age.txt
    # 参加工作年限 -> boxplot_{prefix}_workstart.txt
    # 高处作业年限 -> boxplot_{prefix}_timeinpos.txt
    # 文化程度 -> boxplot_{prefix}_degree.txt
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
            if len(parts) < 15:  # 确保有足够的列（得分 + info各列）
                continue
            try:
                score = float(parts[0])
                if score <= 130:
                    continue

                # 年龄 (假设在第10列，即索引9)
                age_field = parts[9]
                age_parts = age_field.split('年')
                if age_parts and age_parts[0].isdigit():
                    age = int(age_parts[0])
                    if age > 0:
                        age_file.write(f"{age} ")

                # 参加工作年限 (假设在第14列，即索引13)
                work_field = parts[13]
                work = int(work_field)
                if work > 0:
                    work_file.write(f"{work} ")

                # 高处作业年限 (假设在第15列，即索引14)
                time_field = parts[14]
                time_val = int(time_field)
                if time_val > 0:
                    time_file.write(f"{time_val} ")

                # 文化程度 (假设在第12列，即索引11)
                degree_field = parts[11]
                degree = int(degree_field)
                if degree > 0:
                    degree_file.write(f"{degree} ")

            except (ValueError, IndexError):
                continue

    print(f"已完成问卷 {prefix} 的处理，结果文件已生成。")

def main():
    # 读取用户信息文件（所有问卷共用）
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

    # 定义三份问卷的处理参数
    questionnaires = [
        {
            "matrix": "matrix_health.txt",
            "answer": "risk_General Health Questionnaire.txt",
            "prefix": "General Health"
        },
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