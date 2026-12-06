---
title: "[事件] AbstractEmu潜伏十九款商店桌面启动器与省流工具诱授广泛权限并结合本地提权静默自授高危特权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-10"
hop: "Hop-91A"
ui_self_check: "用户从Google Play、三星或亚马逊应用商店下载下载量过万的Lite Launcher桌面启动器、密码管理器或省流助手并授予常规管理权限后，应用利用反沙箱掩护静默提权自授全部敏感权限。"
---

# [事件] AbstractEmu潜伏十九款商店桌面启动器与省流工具诱授广泛权限并结合本地提权静默自授高危特权案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play、三星或亚马逊应用商店下载下载量过万的Lite Launcher桌面启动器、密码管理器或省流助手并授予常规管理权限后，应用利用反沙箱掩护静默提权自授全部敏感权限。

## 1. 事件摘要与核心载体
Lookout威胁实验室披露横跨Google Play、Samsung Galaxy Store与Amazon Appstore的19款恶意实用工具战役AbstractEmu（如下载过万次的Lite Launcher、Data Saver、Password Manager）：这些应用提供真实可用的启动器或清理省流界面降低戒心并诱导用户授予基础设备权限，随后通过代码抽象与反模拟器检测躲过云沙箱，在真机后台利用内核漏洞静默获取Root特权，绕过系统交互弹窗自行授予银行木马所需的全部高危权限。

## 2. 端侧交互行为链（4 阶段）
1. 伪装轻量级桌面启动器、省流器与密码管理等19款实用工具同步上架三大主流应用商店 → 2. 提供正常前台实用工具界面诱导用户下载使用并批准初始运行权限 → 3. 检测真机环境通过后释放加密组件尝试利用CVE-2020-0041等本地漏洞静默提升至Root权限 → 4. 绕过Android运行时权限确认框静默自授高危监控权限并读取其他隔离应用私密数据

## 3. 权威披露原话与界面诱骗信号
> Lookout uncovered 19 utility apps including 'Lite Launcher' on Google Play, Amazon Appstore, and Samsung Galaxy Store embedding AbstractEmu, luring users with functional utility interfaces before gaining privileged access to silently grant themselves dangerous permissions without user interaction.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控第三方桌面启动器与系统工具类应用在运行期释放Native二进制尝试读写内核设备节点或修改SELinux上下文静默自授运行时高危权限的行为。

## 5. 权威一手信源
- [Rooting Malware Makes Comeback: Lookout Discovers Global AbstractEmu Campaign](https://www.lookout.com/threat-intelligence/article/lookout-discovers-global-rooting-malware-campaign)
