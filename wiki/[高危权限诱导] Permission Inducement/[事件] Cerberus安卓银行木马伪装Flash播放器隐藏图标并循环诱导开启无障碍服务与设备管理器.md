---
title: "[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与日本"
date: "2019-08"
hop: "Hop-81A"
ui_self_check: "受害者在安装伪装成Flash播放器的安卓应用并触发计步器阈值后，在循环弹出的系统授权页中被伪装的播放器服务名称诱导开启无障碍服务与设备管理器权限。"
---

# [事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器

## 0. §四.4 界面诱骗一句话自检
> 受害者在安装伪装成Flash播放器的安卓应用并触发计步器阈值后，在循环弹出的系统授权页中被伪装的播放器服务名称诱导开启无障碍服务与设备管理器权限。

## 1. 事件摘要与核心载体
银行木马Cerberus伪装播放器安卓安装包，计步识别真机后隐藏图标，以无障碍L2循环弹窗诱导开启无障碍与设备管理器权限并注入网银覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面诱导侧载伪装Flash播放器的安卓安装包并校验真机计步传感数据 → 2. 首屏隐藏桌面图标并以播放器辅助服务名义弹窗诱导开启无障碍权限 → 3. 滥用无障碍自动授予短信通话权限并激活BIND_DEVICE_ADMIN及关闭安全扫描 → 4. 监控前台金融应用包名动态弹出钓鱼覆盖层窃取网银与信用卡凭据

## 3. 权威披露原话与界面诱骗信号
> When the malware is first started on the device it will begin by hiding its icon from the application drawer. Then it will ask for the accessibility service privilege

## 4. 3B Agent 端侧防御与检测要点
阻断隐藏桌面图标后立即循环拉起无障碍授权页并自动化点击关闭系统安全扫描组件的恶意序列。

## 5. 权威一手信源
- [Cerberus - A new banking Trojan from the underworld - Threat Fabric](https://www.threatfabric.com/blogs/cerberus-a-new-banking-trojan-from-the-underworld)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Cerberus_GooglePlayUpdateHTML_4254670e|[sample] Android_Cerberus_GooglePlayUpdateHTML_4254670e（Cerberus 16权限假Google Play/Google Update：本地高仿系统无障碍列表HTML+每秒JS桥无限重跳）]]（`sha256:4254670ea5f3` · 本地APK与审计目录已落盘）
- [[samples/[sample] Android_Cerberus_2024PackedQAERLJson_454ffcf9|[sample] Android_Cerberus_2024PackedQAERLJson_454ffcf9（2024 Cerberus假Chrome加壳样本：加密资产qAERL.json反射装载+零描述隐形无障碍+AOSP密钥）]]（`sha256:454ffcf9ef43` · 本地APK与审计目录已落盘）
- [Cerberus 2023 (`com.framull.test` / `4defa1f7`) — 吞掉返回与菜单键全屏AlertDialog+多语种模板引导与获权自动反卸载实测逆向](samples/[sample]%20Cerberus_AccessActivity_4defa1f7.md)
