#!/usr/bin/env python3
"""
测试头部偏移比例计算
验证新的1/7比例与之前的0.38比例的差异
"""

def test_headshot_ratio():
    """测试不同身高下的头部偏移计算"""
    
    # 测试不同的目标身高
    test_heights = [100, 150, 200, 250, 300]
    
    print("头部偏移比例测试")
    print("=" * 50)
    print(f"{'目标高度':<10} {'旧比例(0.38)':<15} {'新比例(1/7)':<15} {'差异':<10}")
    print("-" * 50)
    
    for height in test_heights:
        old_offset = height * 0.38
        new_offset = height * (1/7)
        difference = old_offset - new_offset
        
        print(f"{height:<10} {old_offset:<15.2f} {new_offset:<15.2f} {difference:<10.2f}")
    
    print("\n分析:")
    print(f"- 新比例 1/7 ≈ {1/7:.3f}")
    print(f"- 旧比例 0.38")
    print(f"- 新比例比旧比例小 {0.38 - 1/7:.3f}")
    print("- 这意味着瞄准点会更接近身体中心，更符合真实人体比例")
    
    # 测试coordinate_system.py中的比例
    print("\n与coordinate_system.py的一致性:")
    coordinate_ratio = 1/7  # coordinate_system.py中使用的比例
    custom_ratio = 0.38     # 自定义脚本中使用的比例
    print(f"- coordinate_system.py: {coordinate_ratio:.3f}")
    print(f"- 自定义脚本: {custom_ratio:.3f}")
    print(f"- 差异: {abs(coordinate_ratio - custom_ratio):.3f}")
    print("- 说明: 自定义脚本使用更大的偏移比例，瞄准点更靠近头部")

if __name__ == "__main__":
    test_headshot_ratio()