import os
import shutil

RULES = {
    'Images':['.jpg','png','.gif'],
    'Documents':['.txt','.pdf','.docx'],
    'Code':['.py','.c','.cpp']
}


# 要整理的文件夹
base_path = r'D:\PythonProject\FileCleaner\test'

# 文件夹中所有文件的名称列表
files = os.listdir(base_path)

for file in files:
    full_path = os.path.join(base_path,file)
    # 是文件夹就跳过
    if os.path.isdir(full_path):
        continue

    filename,extension = os.path.splitext(file)
    find_or_not = False

    for folder_name,extensions in RULES.items():
        if extension in extensions:
            # 目标文件夹名字
            target_folder_name = folder_name

            # 目标文件夹地址
            target_folder_path = os.path.join(base_path,target_folder_name)
            os.makedirs(target_folder_path,exist_ok=True)

            shutil.move(full_path,target_folder_path)
            print(f'已经移动{file}到{target_folder_name}')
            find_or_not = True
            break
    if not find_or_not:
        target_folder_name = 'else'
        target_folder_path = os.path.join(base_path,target_folder_name)
        os.makedirs(target_folder_path,exist_ok=True)
        shutil.move(full_path,target_folder_path)
        print(f'已经移动{file}到{target_folder_name}')
print('整理完成')

