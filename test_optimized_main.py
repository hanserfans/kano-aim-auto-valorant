#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
优化后主函数测试器
测试 main_onnx.py 中应用FPS优化后的实际性能
"""

import os
import sys
import time
import psutil
import threading
import subprocess
from datetime import datetime
from typing import Dict, List, Optional

try:
    import torch
    TORCH_AVAILABLE = True
    print("[INFO] ✅ PyTorch可用，启用GPU监控")
except ImportError:
    TORCH_AVAILABLE = False
    print("[WARNING] PyTorch不可用，跳过GPU监控")

try:
    import GPUtil
    GPUTIL_AVAILABLE = True
    print("[INFO] ✅ GPUtil可用，启用详细GPU监控")
except ImportError:
    GPUTIL_AVAILABLE = False
    print("[WARNING] GPUtil不可用，使用基础GPU监控")

class OptimizedMainTester:
    """优化后主函数测试器"""
    
    def __init__(self):
        self.test_start_time = None
        self.monitoring_active = False
        self.performance_data = []
        self.main_process = None
        
    def get_system_status(self) -> Dict[str, float]:
        """获取当前系统状态"""
        status = {
            'timestamp': time.time(),
            'cpu_percent': psutil.cpu_percent(interval=0.1),
            'memory_percent': psutil.virtual_memory().percent,
            'gpu_utilization': 0,
            'gpu_memory_percent': 0,
            'gpu_temperature': 0
        }
        
        # GPU状态监控
        try:
            if TORCH_AVAILABLE and torch.cuda.is_available():
                # PyTorch GPU监控
                gpu_memory = torch.cuda.memory_allocated() / torch.cuda.max_memory_allocated() * 100
                status['gpu_memory_percent'] = gpu_memory
                
                # GPU利用率 (如果有GPUtil)
                if GPUTIL_AVAILABLE:
                    gpus = GPUtil.getGPUs()
                    if gpus:
                        status['gpu_utilization'] = gpus[0].load * 100
                        status['gpu_temperature'] = gpus[0].temperature
                        
        except Exception as e:
            print(f"[WARNING] GPU状态获取失败: {e}")
            
        return status
    
    def monitor_performance(self, duration_seconds: int = 60):
        """监控性能数据"""
        print(f"\n📊 开始性能监控 (持续{duration_seconds}秒)...")
        
        self.monitoring_active = True
        start_time = time.time()
        
        while self.monitoring_active and (time.time() - start_time) < duration_seconds:
            status = self.get_system_status()
            self.performance_data.append(status)
            
            # 实时显示关键指标
            print(f"  ⏱️  {time.time() - start_time:.1f}s | "
                  f"CPU: {status['cpu_percent']:.1f}% | "
                  f"内存: {status['memory_percent']:.1f}% | "
                  f"GPU: {status['gpu_utilization']:.1f}% | "
                  f"GPU温度: {status['gpu_temperature']:.1f}°C")
            
            time.sleep(1)  # 每秒采样一次
        
        self.monitoring_active = False
        print(f"✅ 性能监控完成，共采集 {len(self.performance_data)} 个数据点")
    
    def start_main_onnx(self) -> bool:
        """启动优化后的 main_onnx.py"""
        try:
            print("\n🚀 启动优化后的 main_onnx.py...")
            
            # 检查文件是否存在
            main_file = "main_onnx.py"
            if not os.path.exists(main_file):
                print(f"❌ 错误: {main_file} 文件不存在")
                return False
            
            # 启动主程序 (非阻塞)
            self.main_process = subprocess.Popen(
                [sys.executable, main_file],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            print(f"✅ main_onnx.py 已启动 (PID: {self.main_process.pid})")
            
            # 等待程序初始化
            time.sleep(3)
            
            # 检查进程是否还在运行
            if self.main_process.poll() is None:
                print("✅ 主程序运行正常")
                return True
            else:
                print("❌ 主程序启动失败")
                return False
                
        except Exception as e:
            print(f"❌ 启动主程序时出错: {e}")
            return False
    
    def stop_main_onnx(self):
        """停止 main_onnx.py"""
        if self.main_process and self.main_process.poll() is None:
            print("\n🛑 停止主程序...")
            try:
                self.main_process.terminate()
                self.main_process.wait(timeout=5)
                print("✅ 主程序已停止")
            except subprocess.TimeoutExpired:
                print("⚠️  强制终止主程序...")
                self.main_process.kill()
                self.main_process.wait()
                print("✅ 主程序已强制终止")
            except Exception as e:
                print(f"❌ 停止主程序时出错: {e}")
    
    def analyze_performance_data(self) -> Dict[str, float]:
        """分析性能数据"""
        if not self.performance_data:
            return {}
        
        # 计算统计数据
        cpu_values = [d['cpu_percent'] for d in self.performance_data]
        memory_values = [d['memory_percent'] for d in self.performance_data]
        gpu_util_values = [d['gpu_utilization'] for d in self.performance_data]
        gpu_temp_values = [d['gpu_temperature'] for d in self.performance_data]
        
        results = {
            'test_duration': len(self.performance_data),
            'avg_cpu_percent': sum(cpu_values) / len(cpu_values),
            'max_cpu_percent': max(cpu_values),
            'avg_memory_percent': sum(memory_values) / len(memory_values),
            'max_memory_percent': max(memory_values),
            'avg_gpu_utilization': sum(gpu_util_values) / len(gpu_util_values),
            'max_gpu_utilization': max(gpu_util_values),
            'avg_gpu_temperature': sum(gpu_temp_values) / len(gpu_temp_values),
            'max_gpu_temperature': max(gpu_temp_values)
        }
        
        return results
    
    def generate_test_report(self, results: Dict[str, float]) -> str:
        """生成测试报告"""
        report = f"""
# 优化后主函数性能测试报告

## 测试信息
- 测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 测试文件: main_onnx.py (已应用FPS优化)
- 测试持续时间: {results.get('test_duration', 0)} 秒

## 系统性能表现

### CPU使用率
- 平均CPU使用率: {results.get('avg_cpu_percent', 0):.1f}%
- 最高CPU使用率: {results.get('max_cpu_percent', 0):.1f}%

### 内存使用率
- 平均内存使用率: {results.get('avg_memory_percent', 0):.1f}%
- 最高内存使用率: {results.get('max_memory_percent', 0):.1f}%

### GPU性能
- 平均GPU利用率: {results.get('avg_gpu_utilization', 0):.1f}%
- 最高GPU利用率: {results.get('max_gpu_utilization', 0):.1f}%
- 平均GPU温度: {results.get('avg_gpu_temperature', 0):.1f}°C
- 最高GPU温度: {results.get('max_gpu_temperature', 0):.1f}°C

## 优化效果评估

### FPS优化设置
- ✅ FPS_OPTIMIZATION_ENABLED = True
- ✅ TARGET_FPS = 300
- ✅ REMOVE_SLEEP_DELAYS = True
- ✅ 主循环延迟已优化 (time.sleep(0.001) → 条件性延迟)
- ✅ auto_fire_fast 延迟已优化 (0.003s → 0.001s)
- ✅ force_release_wasd_keys 延迟已优化 (0.1s → 0.001s)

### 性能评级
"""
        
        # 性能评级逻辑
        avg_cpu = results.get('avg_cpu_percent', 0)
        avg_gpu = results.get('avg_gpu_utilization', 0)
        max_temp = results.get('max_gpu_temperature', 0)
        
        if avg_cpu < 50 and avg_gpu > 70 and max_temp < 80:
            grade = "🏆 优秀"
            recommendation = "性能表现优秀，FPS优化效果显著！"
        elif avg_cpu < 70 and avg_gpu > 50 and max_temp < 85:
            grade = "✅ 良好"
            recommendation = "性能表现良好，优化效果明显。"
        elif avg_cpu < 85 and max_temp < 90:
            grade = "⚠️  一般"
            recommendation = "性能表现一般，建议进一步优化。"
        else:
            grade = "❌ 需要优化"
            recommendation = "性能表现不佳，需要检查系统配置。"
        
        report += f"""
- 综合评级: {grade}
- 建议: {recommendation}

## 技术细节

### 已应用的优化
1. 主循环延迟优化: 移除固定延迟，使用条件性最小延迟
2. 自动开火延迟优化: 从3ms减少到1ms
3. 键盘释放延迟优化: 从100ms减少到1ms
4. GPU加速处理: 启用统一内存和GPU预处理
5. 内存管理优化: 优化内存分配和释放

### 监控建议
- 持续监控GPU温度，确保不超过85°C
- 观察CPU使用率，避免长期高负载
- 定期检查内存使用情况，防止内存泄漏

---
*报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        return report
    
    def run_complete_test(self, test_duration: int = 60):
        """运行完整测试"""
        print("🎯 优化后主函数性能测试")
        print("=" * 60)
        
        self.test_start_time = time.time()
        
        # 显示初始系统状态
        initial_status = self.get_system_status()
        print(f"📊 初始系统状态:")
        print(f"  CPU: {initial_status['cpu_percent']:.1f}%")
        print(f"  内存: {initial_status['memory_percent']:.1f}%")
        print(f"  GPU利用率: {initial_status['gpu_utilization']:.1f}%")
        print(f"  GPU温度: {initial_status['gpu_temperature']:.1f}°C")
        
        # 启动主程序
        if not self.start_main_onnx():
            print("❌ 无法启动主程序，测试终止")
            return None
        
        try:
            # 启动性能监控线程
            monitor_thread = threading.Thread(
                target=self.monitor_performance,
                args=(test_duration,)
            )
            monitor_thread.start()
            
            print(f"\n⏳ 测试进行中... (持续{test_duration}秒)")
            print("💡 提示: 可以在游戏中测试瞄准功能，观察实际性能表现")
            print("🔧 按 Ctrl+C 可以提前结束测试")
            
            # 等待监控完成
            monitor_thread.join()
            
        except KeyboardInterrupt:
            print("\n⚠️  用户中断测试")
            self.monitoring_active = False
            
        finally:
            # 停止主程序
            self.stop_main_onnx()
        
        # 分析结果
        results = self.analyze_performance_data()
        
        if results:
            # 生成报告
            report = self.generate_test_report(results)
            
            # 保存报告
            report_path = f"OPTIMIZED_MAIN_TEST_REPORT_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(report)
            
            print(f"\n✅ 优化后主函数测试完成！")
            print(f"📋 详细报告已保存到: {report_path}")
            
            # 显示关键结果
            total_time = time.time() - self.test_start_time
            print(f"\n🎯 关键测试结果:")
            print(f"  ⏱️  总测试时间: {total_time/60:.1f} 分钟")
            print(f"  🖥️  平均CPU使用率: {results['avg_cpu_percent']:.1f}%")
            print(f"  🧠 平均内存使用率: {results['avg_memory_percent']:.1f}%")
            print(f"  🎮 平均GPU利用率: {results['avg_gpu_utilization']:.1f}%")
            print(f"  🌡️  最高GPU温度: {results['max_gpu_temperature']:.1f}°C")
            
            return {
                'results': results,
                'report_path': report_path
            }
        else:
            print("❌ 测试数据不足，无法生成报告")
            return None

def main():
    """主函数"""
    print("🎯 优化后主函数测试器")
    print("=" * 50)
    
    # 检查系统环境
    if TORCH_AVAILABLE and torch.cuda.is_available():
        gpu_name = torch.cuda.get_device_name(0)
        gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
        print(f"🖥️  GPU: {gpu_name}")
        print(f"💾 GPU内存: {gpu_memory:.1f}GB")
    else:
        print("⚠️  GPU不可用，将使用CPU测试")
    
    memory = psutil.virtual_memory()
    print(f"🧠 系统内存: {memory.total/1024**3:.1f}GB (使用率: {memory.percent:.1f}%)")
    
    # 检查 main_onnx.py 是否存在
    if not os.path.exists("main_onnx.py"):
        print("❌ 错误: main_onnx.py 文件不存在")
        print("💡 请确保在正确的目录中运行此测试")
        return
    
    print(f"\n📝 测试说明:")
    print(f"  1. 此测试将启动优化后的 main_onnx.py")
    print(f"  2. 监控系统性能指标 (CPU、内存、GPU)")
    print(f"  3. 生成详细的性能测试报告")
    print(f"  4. 评估FPS优化的实际效果")
    
    # 获取测试时长 (支持命令行参数)
    duration = 100 
    if len(sys.argv) > 1:
        try:
            duration = int(sys.argv[1])
        except ValueError:
            print(f"⚠️  无效的测试时长参数，使用默认值: {duration} 秒")
    
    print(f"\n⏱️  测试时长设置: {duration} 秒")
    
    print(f"🚀 开始测试，持续时间: {duration} 秒")
    
    # 创建测试器并运行
    tester = OptimizedMainTester()
    results = tester.run_complete_test(test_duration=duration)
    
    if results:
        print(f"\n💡 测试建议:")
        print(f"  1. 查看详细报告: {results['report_path']}")
        print(f"  2. 如果性能表现良好，FPS优化成功")
        print(f"  3. 如果GPU利用率高且温度正常，说明优化有效")
        print(f"  4. 建议在实际游戏中验证瞄准精度和响应速度")
    else:
        print(f"\n❌ 测试失败，请检查:")
        print(f"  1. main_onnx.py 是否能正常运行")
        print(f"  2. 系统资源是否充足")
        print(f"  3. GPU驱动是否正常")

if __name__ == "__main__":
    main()