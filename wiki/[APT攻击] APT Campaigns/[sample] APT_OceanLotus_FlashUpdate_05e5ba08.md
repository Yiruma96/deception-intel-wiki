# [sample] APT32 OceanLotus 伪装文档与假 Flash 更新器 macOS 样本（OceanLotus 实样）

* **攻击类型**：APT 定向鱼叉投递 · macOS 双扩展名伪装文档包与脚本加载器（关联同族假 Adobe Flash 更新器诱骗）
* **活跃时间与地区**：历史样本池归档（`ObjectiveSee_Local` / `MalwareBazaar`） · 归属关联 APT32（`OceanLotus`）活动序列，实样文件名呈越南语定向主题（`ALL tim nha Chi Ngoc Canada`） · 原档案未披露具体受害人数、感染量与涉案金额
* **涉事软件与样本**：实测主载荷 `ALL tim nha Chi Ngoc Canada`（`869,943` 字节 bash 脚本，SHA-256：`48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f`） · 原档案关联套件另含 `OceanLotus.A/FlashUpdate.app`（`Info.plist` 记录 `CFBundleIdentifier=com.apple.Application`、执行名 `EmptyApplication`、`LSUIElement=True`）及 `OceanLotus.F/2nd-stage.bin`（记录哈希 `05e5ba08be06f2d0e2da294de4c559ca33c4c28534919e5f2f6fc51aed4956e3`，归档包 `e63ffe97740b4abae9e07defbe84feadc5a024e33c2b984a6686729119b7fcd4`） · 平台：`macOS` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OceanLotus_48e3609f543e_OceanLotus.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OceanLotus_48e3609f543ea4a8.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向主题诱饵与伪装应用包投递

* **行为序列与强迫交互**：
  1. 攻击者以越南语找房/信件主题 `ALL tim nha Chi Ngoc Canada` 命名诱饵，结合 `.app`/`.doc` 双扩展名应用包形态投递给 macOS 目标。
  2. 同归档关联样本亦采用假冒 `FlashUpdate.app` 伪装为 Adobe Flash 更新器，诱导受害者在日常办公或软件更新场景中主动打开应用包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：隔离属性清除与系统身份隐藏

* **行为序列与强迫交互**：
  1. 受害者触发应用包后，落盘主载荷（`48e3609f...` bash 脚本）启动，利用随机化变量名实现路径自定位。
  2. 脚本调用 `xattr` 清除目标文件上的 `com.apple.quarantine` 隔离扩展属性，以规避 macOS Gatekeeper 侧载确认机制。
  3. 据原档案关联组件记录，`FlashUpdate.app` 在 `Info.plist` 中将 `CFBundleIdentifier` 设为 `com.apple.Application` 冒充系统命名空间，并设置 `LSUIElement=True` 隐藏 Dock 与应用切换器图标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段 Mach-O 载荷释放与潜在驻留

* **行为序列与强迫交互**：
  1. 脚本将内嵌的 Base64 编码数据块解码写入临时目录并赋予可执行权限后拉起执行；解码头部魔数为 `0xCAFEBABE`（Universal Fat 二进制）。
  2. 据原档案记录，该家族二阶段载荷通常结合 `LaunchAgents` 注册持久化并实施浏览器或凭据窃取；但在当前本地单包取证中，内嵌二阶段二进制未进一步静态解包，具体远控与外传细节处于静态不透明边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **脚本结构与静态指标（实样 `48e3609f...`，`869,943` 字节）**：
  * 文件头魔数为 `23 21 2f 62`（`#!/bin/b`），确认为 ASCII bash 脚本而非独立 Mach-O 可执行文件。
  * **变量随机混淆**：脚本内使用随机命名变量（如 `NiIASKWgwKHzfjHn`、`RLJQXaUXkiFodbEn`）配合 `BASH_SOURCE` 定位自身目录，降低静态特征命中率。
  * **隔离属性剥离与载荷封装**：存在针对 `com.apple.quarantine` 的批量 `xattr` 清理模式，并内嵌前缀为 `yv66vg`（解码对应 `0xCAFEBABE`）的 Base64 二阶段二进制块。
* **关联套件配置特征（据原档案记录）**：
  * `Info.plist` 伪造系统级包名 `CFBundleIdentifier=com.apple.Application` 与后台隐身标志 `LSUIElement=True`（注：本地单包实样 `48e3609f...` 为脚本形态，未直接包含独立的 `Info.plist` 与 `2nd-stage.bin`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] OceanLotus APT32 双扩展名文档与假macOS办公包定向渗透.md`）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` / `MalwareBazaar` · SHA-256：`48e3609f543ea4a8de0c9375fa665ceb6d2dfc0085ee90fa22ffaced0c770c4f`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OceanLotus_48e3609f543e_OceanLotus.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OceanLotus_48e3609f543ea4a8.bin`
