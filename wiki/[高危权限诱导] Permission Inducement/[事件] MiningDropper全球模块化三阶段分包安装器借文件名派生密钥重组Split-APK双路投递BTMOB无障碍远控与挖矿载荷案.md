---
title: "[事件] MiningDropper全球模块化三阶段分包安装器借文件名派生密钥重组Split-APK双路投递BTMOB无障碍远控与挖矿载荷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-104A"
ui_self_check: "受害者安装看似普通的首阶段应用并按引导批准组件更新安装后，底层三阶段原生模块利用文件名派生AES密钥将三块加密资产碎片现场拼装为完整Split-APK，进一步诱导开启无障碍服务实现解锁手机、WebSocket实时看屏与静默挖矿。"
---

# [事件] MiningDropper全球模块化三阶段分包安装器借文件名派生密钥重组Split-APK双路投递BTMOB无障碍远控与挖矿载荷案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装看似普通的首阶段应用并按引导批准组件更新安装后，底层三阶段原生模块利用文件名派生AES密钥将三块加密资产碎片现场拼装为完整Split-APK，进一步诱导开启无障碍服务实现解锁手机、WebSocket实时看屏与静默挖矿。

## 1. 事件摘要与核心载体
Cyble披露大规模模块化Android投放战役`MiningDropper`精巧的三阶段`Split-APK`重组拆盾与双分支载荷投递链：为彻底规避静态杀软与商店/安全守护对完整木马DEX的识别，首阶段应用与二阶段加密包`jajmanpongids.zip`层层递进释放携带ARM原生库与XOR字符串混淆的三阶段分包安装器模块（`enchantmentcrosses`）；该模块使用由资产文件名动态派生的AES密钥解密`assets`目录下的三枚分包组件并现场合并重构出完整的最终恶意APK诱导安装——在远控分支落地`BTMOB RAT`（诱导开启无障碍服务自动批准其余权限、解锁设备、WebView注入窃密及WebSocket实时投屏录音），在算力分支则解密落地门罗币等静默挖矿模块。

## 2. 端侧交互行为链（4 阶段）
1. 诱导用户安装经过多层打包隐藏的首阶段伪装APK，层层解包释放含ARM原生混淆库的三阶段Split-APK安装模块 → 2. 利用资产文件名派生AES密钥在本地解密三枚加密分包碎片，动态合并重构出完整最终APK并拉起安装会话 → 3. 分支A落地`BTMOB RAT`：弹窗诱导用户开启无障碍服务，自动模拟点击放行后续权限、记录解锁口令并开启WebSocket实时控屏 → 4. 分支B按配置解密单文件算力载荷，在后台空闲时段静默占用移动SoC资源实施加密货币挖矿

## 3. 权威披露原话与界面诱骗信号
> Cyble分析证实，全球化运行的MiningDropper在第三阶段充当Split-APK分包重构安装器，使用文件名派生的AES密钥解密合并多枚加密资产还原出BTMOB RAT，进而诱导开启无障碍服务解锁设备、模拟触控并通过WebSocket实时监控屏幕与录音。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层重点监控`PackageInstaller.Session`多文件分包写入流（Split-APK Session）：凡由非商店应用从自身高熵`assets`解密字节流现场拼装APK且重构包内含`BIND_ACCESSIBILITY_SERVICE`者，在安装提交阶段直接拦截。

## 5. 权威一手信源
- [MiningDropper: A Global Modular 3-Stage Split-APK Android Campaign Delivering BTMOB RAT - Cyble](https://cyble.com/blog/miningdropper-global-modular-android-malware/)
