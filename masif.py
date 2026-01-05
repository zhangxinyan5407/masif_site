import os
import subprocess

# 立即导入ADAM依赖（如果失败则使用fallback）
# -------------------------------------------------------------------------
try:
    from adam_community.tool import Tool
    print("✅ adam_community.tool 导入成功")
except ImportError as e:
    print(f"⚠️ adam_community.tool 导入失败，使用fallback: {e}")
    # 创建一个简单的Tool基类作为fallback
    class Tool:
        def __init__(self):
            pass
#print(f"当前工作目录：{os.getcwd()}")
#print("\n当前目录下的文件和文件夹：")
#print("-" * 50)

# 列出所有文件和目录
#for item in os.listdir('.'):
#    item_path = os.path.join('.', item)
#    if os.path.isdir(item_path):
#        print(f"[目录] {item}/")
#    elif os.path.isfile(item_path):
#        size = os.path.getsize(item_path)
#        print(f"[文件] {item} ({size} 字节)")
#    else:
#        print(f"[其他] {item}")
class MasifSitePredictor(Tool):
    """
    使用masif_site进行蛋白质表面预测
    直接导入本地PDB文件运行，不进行网络下载。
    """
    DISPLAY_NAME = "蛋白质表面预测工具"
    NETWORK = True
    SIF = "masif:1.0.0"
    
    def call(self, kwargs):
        # 获取输入参数
        args = kwargs.get('args', {})
        pdb_file = args.get('pdb_file')
        chain_id = args.get('chain_id', 'A')  # 默认链ID为A
        
        # 1. 验证输入文件是否存在
        if not pdb_file:
            return {
                'exit_code': 1,
                'stderr': '错误：未提供PDB文件路径 (pdb_file)'
            }
            
        if not os.path.exists(pdb_file):
            return {
                'exit_code': 1,
                'stderr': f'错误：文件不存在，请检查路径: {pdb_file}'
            }
            
        # 2. 准备运行标识符
        # 获取文件名（不含扩展名），例如: /path/to/4ZQK.pdb -> 4ZQK
        file_basename = os.path.splitext(os.path.basename(pdb_file))[0]
        
        # 构造运行ID，例如: 4ZQK_A
        run_id = f"{file_basename}_{chain_id}"
        
        print(f"开始处理本地文件: {pdb_file}")
        print(f"运行ID: {run_id}, 链ID: {chain_id}")
        
        # 3. 构建三条命令
        # 注意：这些shell脚本(.sh)必须存在于镜像的工作目录中
        # commands = [
        #     # 命令1: 数据准备
        #     f"./data_prepare_one.sh --file {pdb_file} {run_id}",
            
        #     # 命令2: 预测位点
        #     f"./predict_site.sh {run_id}",
            
        #     # 命令3: 生成PLY文件
        #     f"./color_site.sh {run_id}"
        # ]

        commands = [
            ['bash', './data_prepare_one.sh', '--file', f'{pdb_file}', f'{run_id}'],
            # # 命令1: 数据准备
            # f"./data_prepare_one.sh --file {pdb_file} {run_id}",
             ['bash', './predict_site.sh', '--file', f'{pdb_file}', f'{run_id}'],
            # # 命令2: 预测位点
            # f"./predict_site.sh {run_id}",
             ['bash', './color_site.sh ', '--file', f'{pdb_file}', f'{run_id}'],
            # # 命令3: 生成PLY文件
            # f"./color_site.sh {run_id}"
        ]

        
        # 4. 依次执行命令
        for i, cmd in enumerate(commands, 1):
            print(f"执行命令 {i}/3: {cmd}")
            result = subprocess.run(
                cmd,
                cwd="/masif/data/masif_site",  # 在这里指定工作目录
                stdout=subprocess.PIPE,      # 捕获标准输出
                stderr=subprocess.PIPE,      # 捕获标准错误
                universal_newlines=True 
            )
            # result = runCmd(cmd)

            if result.returncode != 0:
                # 获取错误信息
                stderr = result.stderr or result.stdout or '未知错误'
                print(f"命令执行失败: {stderr}")
                return {
                    'exit_code': result.returncode,
                    'stderr': f'第{i}步命令执行失败: {stderr}'
                }
            print(f"命令 {i}/3 执行成功")
            
            # if result.get('exit_code') != 0:
            #     # 获取错误信息
            #     stderr = result.get('stderr', '') or result.get('stdout', '未知错误')
            #     print(f"命令执行失败: {stderr}")
            #     return {
            #         'exit_code': result.get('exit_code', 1),
            #         'stderr': f'第{i}步命令执行失败: {stderr}'
            #     }
            # print(f"命令 {i}/3 执行成功")
        
        # 5. 查找输出的PLY文件
        # masif_site通常会在特定目录下生成PLY文件，我们需要找到它
        output_file = self._find_output_ply(run_id)
        
        if output_file and os.path.exists(output_file):
            print(f"预测成功！输出文件: {output_file}")
            return {
                'exit_code': 0,
                'stdout': f'预测成功，已生成文件: {os.path.basename(output_file)}',
                'output_files': [output_file],
                'output_file': output_file
            }
        else:
            # 如果没找到预期的文件，尝试扫描当前目录下所有的ply
            all_ply = self._scan_all_ply()
            if all_ply:
                print(f"找到预测文件: {all_ply}")
                return {
                    'exit_code': 0,
                    'stdout': f'预测完成 (扫描到文件): {os.path.basename(all_ply)}',
                    'output_files': [all_ply],
                    'output_file': all_ply
                }
            
            return {
                'exit_code': 1,
                'stderr': '所有命令执行完毕，但未找到生成的 .ply 预测文件'
            }
    
    def _find_output_ply(self, run_id):
        """
        在常见位置查找生成的PLY文件
        """
        # 可能的输出路径列表
        # masif_site 1.0 通常输出到 input/{run_id}/ 目录或当前目录
        possible_paths = [
            f"{run_id}.ply",                     # 当前目录
            f"./{run_id}.ply",
            f"input/{run_id}/{run_id}.ply",      # input子目录
            f"input/{run_id}/{run_id}_site.ply", # 带site后缀
            f"{run_id}_site.ply",
            f"output/{run_id}.ply"
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        return None

    def _scan_all_ply(self):
        """
        扫描当前目录下最新的.ply文件
        """
        ply_files = []
        for root, dirs, files in os.walk('.'):
            # 限制搜索深度，避免太深
            if root.count(os.sep) > 3:
                continue
                
            for f in files:
                if f.endswith('.ply'):
                    full_path = os.path.join(root, f)
                    try:
                        mtime = os.path.getmtime(full_path)
                        ply_files.append((mtime, full_path))
                    except:
                        pass
                        
        if ply_files:
            # 返回最新修改的文件
            ply_files.sort(key=lambda x: x[0], reverse=True)
            return ply_files[0][1]
        return None

    def inputShow(self, **kwargs):
        args = kwargs.get('args', {})
        pdb_file = args.get('pdb_file', '未指定文件')
        chain_id = args.get('chain_id', 'A')
        return f"正在使用本地文件进行预测: {os.path.basename(pdb_file)} (链: {chain_id})"

    def outputShow(self, kwargs):
        if kwargs.get('exit_code') == 0:
            files = kwargs.get('output_files', [])
            if files:
                return f"✓ 预测完成！\n输出文件: {files[0]}", files
            return "✓ 预测完成", []
        else:
            return f"✗ 失败: {kwargs.get('stderr', '未知错误')}", []
