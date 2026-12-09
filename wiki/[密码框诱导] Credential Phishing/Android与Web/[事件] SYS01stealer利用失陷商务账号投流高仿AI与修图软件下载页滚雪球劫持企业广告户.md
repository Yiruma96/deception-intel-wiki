# [事件] SYS01stealer利用失陷商务账号投流高仿AI与修图软件下载页滚雪球劫持企业广告户

* **攻击类型**：高危权限诱导 · 恶意广告投流（Malvertising）与桌面信息窃密木马（DLL 侧加载 / Electron 载荷劫持企业商务广告账户）
* **活跃时间与地区**：2022 年 5 月首次出现（Morphisec 自 2022 年 11 月追踪并于 2023 年初公开；Trustwave 于 2024 年 7 月分析；Bitdefender 于 2024 年 10 月披露持续扩散） · 全球范围（波及关键政府基础设施雇员、制造业及跨行业商务广告账号持有人，Facebook 恶意广告重点定向 45 岁及以上男性） · 2024 年活动动用近百个恶意域名同时承载载荷分发与实时 C2 运营
* **涉事软件与样本**：恶意家族 SYS01stealer（配置中固定标识 Bot 名 `SYS01`，早期曾被误归因于 Ducktail，加载手法与 S1deload 相近）；仿冒主题包括 AI 软件、照片编辑器、Windows 主题、VPN、游戏、破解软件、影视流媒体与成人内容；引流渠道覆盖 Facebook、YouTube、LinkedIn、Google 广告及 Google Sites / True Hosting 仿冒落地页；被滥用的合法签名白程序包括 Western Digital `WDSyncService.exe`、`WDDiscovery.exe` 与 Garmin `ElevatedInstaller.exe` 等；核心窃密载荷由 Inno-Setup 安装器释放的 PHP 组件构成，并演进出 Rust、Nuitka Python 及 Electron/ASAR 加载器形态（完整 ZIP/安装器样本哈希与历史 C2 列表见 Morphisec 原文）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：失陷商务账号投流与品牌仿冒引流

* **行为序列与强迫交互**：
  1. 攻击者利用已劫持的 Facebook 商业账号、虚假社交主页以及 Google、Facebook、YouTube、LinkedIn 等主流广告平台，冒充受信任软件品牌批量投放恶意推广广告。
  2. 用户点击广告后跳转至托管在 Google Sites 或 True Hosting 上的高仿软件官网落地页，被引导下载桌面端程序压缩包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意广告与仿冒落地页假借知名品牌名义，推广免费或热门的 AI 软件、照片编辑工具、Windows 主题、VPN、游戏、影视流媒体及破解程序，诱导受害者点击下载桌面安装包。

#### 阶段 2：伪装压缩包下载与假报错弹窗掩护

* **行为序列与强迫交互**：
  1. 受害者从仿冒页下载 ZIP 压缩包并解压，包内将合法签名白程序伪装成待打开的应用、游戏或媒体/图像文件，同时隐藏恶意 DLL 与诱饵/载荷文件（2024 年新变体则在压缩包内直接封装 Electron 应用）。
  2. 受害者双击伪装可执行文件后，恶意逻辑在后台静默启动，同时向前台展示诱饵 HTML 页面或虚假报错对话框，掩饰真实载荷落地过程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**（运行后伪装消息框）
> * 部分变体在受害者双击伪装程序后弹出虚假系统消息框，提示程序执行未成功，或告知用户需安装相应「framework（运行框架）」方可打开目标文件，借此转移注意力并掩护后台执行。

![阶段 2 实景（报告原图）：Morphisec 披露的 SYS01stealer 完整感染链（社媒广告/虚假资料下载 ZIP → 合法白程序侧加载恶意 DLL → Inno-Setup 释放 PHP 窃密脚本并外传数据）](../../assets/report_screenshots/p1_perm/www-morphisec-com-5c4798e9a9_3dc5dc15.png)

#### 阶段 3：白加黑侧加载、防检测绕过与持久化驻留

* **行为序列与强迫交互**：
  1. 合法签名程序借助 DLL 搜索顺序机制静默加载同目录隐藏的恶意 DLL（或由 Electron ASAR 包内脚本接管执行），先进行沙箱环境检测并尝试修改安全软件排除路径以规避查杀。
  2. 加载器随后解码本地隐藏载荷或从远程服务器拉取下一阶段 Inno-Setup 安装器，以静默无提示方式释放完整的嵌入式 PHP 运行环境与窃密脚本，并通过隐藏控制台工具与系统计划任务建立开机自启与周期性轮询持久化，执行完毕后删除中间落地文件以清理痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（全程静默后台执行）。

#### 阶段 4：浏览器凭据搜刮与商业广告户滚雪球接管

* **行为序列与强迫交互**：
  1. 驻留的 PHP 窃密核心遍历 Chromium 系浏览器，提取保存的登录凭据、浏览记录与 Cookie，并借助辅助解密模块获取受保护的浏览器加密密钥。
  2. 载荷重点识别受害者是否处于 Facebook 登录状态，提取核心会话 Cookie 并通过 Facebook 接口拉取企业商务与广告账户敏感资产回传 C2；攻击者随即接管失陷商业广告账户继续投放新一轮恶意广告，形成低成本自繁殖扩散闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **多形态白加黑与载荷迭代**：从早期滥用 Western Digital、Garmin 等签名白程序侧载 SmartAssembly 混淆 DLL，逐步演进出 Rust/Nuitka Python 中间加载器及 2024 年新增的 Electron/ASAR 打包形式，在安全厂商拦截旧加载器后迅速更换外壳重新投流。
* **嵌入式 PHP 窃密与商用编码混淆**：核心窃密模块采用独立部署的 PHP 脚本体系，早期为明文实现，后期引入商用编码器 ionCube 及自研 Zephir 扩展对脚本进行混淆保护，并结合控制台隐藏工具静默运行。
* **主动防御规避与模块化 C2 任务**：具备分析环境/沙箱探测、尝试添加 Microsoft Defender 排除路径等对抗机制；客户端生成唯一机器标识周期性向 C2 拉取任务，支持浏览器全量凭据窃取、指定文件上传、任意指令执行与自我更新等模块化能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Morphisec: How SYS01 Stealer Hijacks Facebook Business Accounts](https://www.morphisec.com/blog/sys01stealer-facebook-info-stealer)
  * [The Hacker News (Bitdefender): Malvertising Hijacks Accounts to Spread SYS01stealer](https://thehackernews.com/2024/10/malvertising-campaign-hijacks-facebook.html)
