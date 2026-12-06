---
title: "[事件] Pradeo实测Android 16上Shizuku单次授权赋予木马uid 2000 Shell特权：免弹窗静默安装、跨应用读日志与27类越权指令剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-109A"
ui_self_check: "应用以“免Root高级优化”或利用无障碍5秒自动配对无线调试诱导完成一次Shizuku授权，此后木马即继承ADB Shell（uid 2000）特权，后续静默装包、自授敏感权限与读取全局logcat不再弹出任何确认框。"
---

# [事件] Pradeo实测Android 16上Shizuku单次授权赋予木马uid 2000 Shell特权：免弹窗静默安装、跨应用读日志与27类越权指令剖析案

## 0. §四.4 界面诱骗一句话自检
> 应用以“免Root高级优化”或利用无障碍5秒自动配对无线调试诱导完成一次Shizuku授权，此后木马即继承ADB Shell（uid 2000）特权，后续静默装包、自授敏感权限与读取全局logcat不再弹出任何确认框。

## 1. 事件摘要与核心载体
继 `RedHook` 木马在野滥用开源工具 `Shizuku` 提权后，Pradeo 安全实验室在 Android 16 真机上构建测试应用对 `41` 项系统指令开展了有/无 `Shizuku` 对照实测，量化揭示了该“非漏洞型合法提权通道”的破坏半径：只要受害者被话术诱导或经无障碍自动连点开启无线调试完成**单次** `Shizuku` 授权，普通沙箱应用即获得等同于电脑连接 ADB 的 `uid 2000`（`shell`）特权，且不会破坏 Bootloader 锁定与 Play Integrity 完整性校验；实测中 **`27/41` 项指令**返回越界敏感数据，包括跨应用读取全量 `logcat` 缓冲区、免确认弹窗静默安装子 APK、直接调用 `pm grant` 自授运行时敏感权限以及修改受保护系统设置，四大典型滥用场景在 Android 16 上全部复现成功。

## 2. 端侧交互行为链（4 阶段）
1. **L0 高级玩机工具伪装或无障碍前置搭桥**：木马伪装免 Root 系统增强工具诱导用户配对 `Shizuku`，或在取得无障碍后自动连点开发者选项与无线调试配对码静默拉起 `Shizuku` 服务。
2. **L1 单次Shizuku绑定跨入uid 2000特权域**：通过 `Shizuku` Binder 接口完成一次性授权委托，在不解锁 Bootloader、不触发 Root 告警前提下拿到 `shell (uid 2000)` 权限。
3. **L2–L3 免弹窗静默赋权与静默装包**：直接驱动系统 `PackageInstaller` 静默下发安装二阶段载荷，并免除系统运行时权限确认框为自身或同伙包授予高敏权限。
4. **L4 全局logcat窃听与持久化驻留**：跨沙箱读取全机应用与系统组件打印至 `logcat` 的敏感令牌与活动状态，修改受保护配置实现抗清理驻留。

## 3. 权威披露原话与界面诱骗信号
> Android 16 真机对照实验证实，一旦攻击者借诱导或无障碍辅助拿下单次 Shizuku 授权，恶意应用即可在不破坏设备 Root 完整性校验的前提下行使 uid 2000 Shell 特权，实现免弹窗静默安装、跨沙箱读日志与无感自授权限。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：重点筛查集成 `moe.shizuku.api` / Binder 代理代码且并非开源透明玩机工具的未知签名 APK。
- **page-tagger（页面打标）**：拦截任何引导普通用户开启“开发者选项 -> 无线调试 -> 使用配对码配对设备”并授权未知客户端的页面与浮窗。
- **HSDR + 3B Agent**：端侧持续检测 `Shizuku` 服务活跃态与 `uid 2000` 发起的异常 `pm install` / `pm grant` / `logcat` 读取行为，在金融应用启动时提示关闭无线调试与 `Shizuku` 委托。

## 5. 权威一手信源
- [Shizuku on Android 16: Measuring uid 2000 Shell Privilege Escalation, Silent Install & Promptless Permission Grants - Pradeo](https://pradeo.com/en/blog/shizuku-the-legitimate-tool-that-gives-malware-access-to-android/)
