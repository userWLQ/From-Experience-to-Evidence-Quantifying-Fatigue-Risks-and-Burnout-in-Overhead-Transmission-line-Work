import re
from collections import defaultdict

def process_file(input_filename, output_filename):

    risk_average = defaultdict(lambda: defaultdict(int))
    count = 0

    with open(input_filename, "r", encoding="utf-8") as f:
        for line in f:
            # 跳过包含特定字符的行
            if "、" in line or "all" in line:
                continue
            line = line.strip()
            if not line:
                continue
            parts = re.split(r'\s+', line)
            count += 1
            # 从第1列开始（第0列是用户ID）
            for i in range(1, len(parts)):
                try:
                    value = int(parts[i])
                    if value > 0:
                        risk_average[i][value] += 1
                except ValueError:
                    continue

    with open(output_filename, "w", encoding="utf-8") as out_file:
        # 按问题编号排序
        for question in sorted(risk_average.keys()):
            out_file.write(f"{question}\t")
            print(f"{question}\t", end="")

            timu = risk_average[question]

            # 按选项出现次数降序排序
            sorted_items = sorted(timu.items(), key=lambda x: x[1], reverse=True)

            # 创建排名字典（选项值: 排名）
            rank_dict = {}
            for rank, (option_value, count_val) in enumerate(sorted_items, start=1):
                rank_dict[option_value] = rank

            # 计算比率并按出现顺序输出
            ratio_list = []
            for option_value, count_val in sorted_items:
                ratio = option_value / rank_dict[option_value]
                ratio_list.append(f"{ratio:.2f}")

            # 补全缺失选项（值0.00）
            for option_value in range(1, 7):
                if option_value not in timu:
                    ratio_list.append("0.00")

            out_file.write(",".join(ratio_list) + "\t")
            print(",".join(ratio_list) + "\t", end="")

            # 计算统计指标
            sorted_values = sorted(timu.values(), reverse=True)
            total = sum(timu.values())
            total_num = 0

            for i, count_val in enumerate(sorted_values, start=1):
                total_num += i * count_val

            expect_num = total_num / total

            total_num2 = 0
            for i, count_val in enumerate(sorted_values, start=1):
                deviation = i - expect_num
                total_num2 += (deviation ** 2) * count_val

            var_num = total_num2 / total

            penalty_num1 = expect_num + 2 * var_num
            penalty_num2 = expect_num + var_num

            out_line = f"{expect_num:.4f}\t{var_num:.4f}\t{penalty_num1:.4f}\t{penalty_num2:.4f}\n"
            out_file.write(out_line)
            print(out_line.strip())

    print(f"已处理文件 {input_filename}，总记录数：{count}")

if __name__ == "__main__":
    # 定义输入文件和对应的输出文件
    file_pairs = [
        ("risk_General Health Questionnaire.txt", "matrix_health.txt"),
        ("risk_Mental Health Questionnaire.txt", "matrix_mental.txt"),
        ("risk_Occupational Psychology Questionnaire.txt", "matrix_occupational.txt")
    ]
    for in_file, out_file in file_pairs:
        process_file(in_file, out_file)