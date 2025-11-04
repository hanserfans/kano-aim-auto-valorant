"""
测试配置修复是否生效
"""

def test_config_fix():
    """测试配置修复"""
    print("🔧 测试配置修复")
    print("=" * 50)
    
    try:
        # 导入扳机系统
        from auto_trigger_system import get_trigger_system
        
        # 获取扳机系统实例
        trigger = get_trigger_system()
        
        print("📋 修复前的配置:")
        print(f"   • shots_per_trigger: {trigger.shots_per_trigger}")
        print(f"   • shot_interval: {trigger.shot_interval}")
        print(f"   • cooldown_duration: {trigger.cooldown_duration}")
        
        # 重新加载配置
        print("\n🔄 重新加载配置...")
        if trigger.reload_config():
            print("✅ 配置重新加载成功")
            
            print("\n📋 修复后的配置:")
            print(f"   • shots_per_trigger: {trigger.shots_per_trigger}")
            print(f"   • shot_interval: {trigger.shot_interval}")
            print(f"   • cooldown_duration: {trigger.cooldown_duration}")
            
            # 检查是否与config.py一致
            try:
                from config import autoFireShots
                print(f"\n📄 config.py中的autoFireShots: {autoFireShots}")
                
                if trigger.shots_per_trigger == autoFireShots:
                    print("✅ 配置已同步！shots_per_trigger与autoFireShots一致")
                else:
                    print(f"⚠️ 配置不一致：shots_per_trigger={trigger.shots_per_trigger}, autoFireShots={autoFireShots}")
                    
            except Exception as e:
                print(f"❌ 读取config.py失败: {e}")
                
        else:
            print("❌ 配置重新加载失败")
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    test_config_fix()