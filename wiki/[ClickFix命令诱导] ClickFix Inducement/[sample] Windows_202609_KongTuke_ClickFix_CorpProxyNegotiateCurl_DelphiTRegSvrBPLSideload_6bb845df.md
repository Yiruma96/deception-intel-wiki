# [sample] Windows 2026-09 KongTuke ClickFix 企业代理穿透与 Delphi BPL 侧载批处理实样（6bb845df）

* **攻击类型**：ClickFix / FileFix 命令诱导 · 企业代理认证穿透与组件包侧载加载器
* **活跃时间与地区**：首次捕获日期 `2026-09-23`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪装扩展名为 `.ps1` 的 Windows 批处理下载加载脚本（原始交付名 `b`，实际体积 `2,308` 字节）；关联 `KongTuke` / `TAG-124` / `LandUpdate808` 分发集群（家族标签 `KongTuke-BPLSideload-Batch`，同日另关联 `appkey5484[.]com` 变体 `e9f8f009`）；投递白组件 `TRegSvr.exe` 与恶意包 `vclimg370.bpl`；下载端点 `hxxps://webguard5639[.]com/ue?t=BRNoH0D0&f=e` 与 `hxxps://webguard5639[.]com/ue?t=BRNoH0D0&f=b&n=3`；目录落点 `%APPDATA%\Microsoft\Windows\Themes` 与 `%LOCALAPPDATA%\Microsoft\Windows\Explorer`；SHA-256 `6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/KongTuke-BPLSideload-Batch_6bb845dfe223_6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/KongTuke-BPLSideload-Batch_6bb845dfe223a23c.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：KongTuke 假验证或 FileFix 网页引导执行批处理载荷

* **行为序列与强迫交互**：
  1. 受害者在被篡改站点遭遇 KongTuke 假验证或 FileFix 诱导提示，按界面步骤触发本地命令执行后拉取一阶段脚本。
  2. 注：本单包实样为纯投递批处理实体，前端网页诱骗界面未包含在本文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统主题与资源管理器缓存目录可写性探测

* **行为序列与强迫交互**：
  1. 脚本优先尝试在用户配置下的系统主题目录创建并试写临时探测标记 `~$w`，验证可写性后随即清理；若失败则回退至资源管理器本地缓存目录执行相同探测，借系统常见路径隐藏后续落地文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：启用域凭据代理协商穿透企业网关拉取组件

* **行为序列与强迫交互**：
  1. 确定可写目录后，脚本调用系统内置 `curl.exe` 并显式启用当前登录域账户的代理协商与证书吊销跳过机制穿透政企内网代理（同时内置直连回退逻辑），分别从远端服务端下载合法 Delphi 注册工具 `TRegSvr.exe` 与恶意运行时包 `vclimg370.bpl`，并写入活动标记文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：注册自定义协议处理器经资源管理器触发 BPL 侧载

* **行为序列与强迫交互**：
  1. 脚本在当前用户注册表分支清理既有冲突项后，注册自定义 URL 协议处理器关联至下载的 `TRegSvr.exe` 与 `vclimg370.bpl`。
  2. 最后通过调用系统资源管理器打开该自定义协议链接，借 `explorer.exe` 间接拉起白程序加载恶意 `.bpl` 模块，实现后续远控或窃密器植入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **格式伪装与企业环境适配**：
  * 样本保存为 `.ps1` 扩展名但实为纯 Windows 批处理脚本；网络拉取阶段复用系统自带下载工具并开启域认证代理协商特性，针对性适配存在出口认证代理与 TLS 检查的企业内网环境。
* **冷门 Delphi 运行时包侧载与协议劫持**：
  * 放弃常规 DLL 侧载路径，转而组合 `TRegSvr.exe` 与 `.bpl` 包格式，并借助用户态自定义协议注册与 `explorer.exe` 拉起实现进程上下文转换与间接执行。
* **防御判定要点**：针对“系统主题/缓存目录出现可执行文件与 `.bpl` 落盘 + 非标准脚本调用带代理协商参数的下载器 + 注册用户态自定义 URL 协议经资源管理器触发白程序加载”的特征链，应在终端行为与目录监控侧协同阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389`）：[bazaar.abuse.ch/sample/6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389/](https://bazaar.abuse.ch/sample/6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389/)
  * 样本总库归档（原始加密归档）：[KongTuke-BPLSideload-Batch_6bb845dfe223_6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/KongTuke-BPLSideload-Batch_6bb845dfe223_6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.zip)
  * 样本总库归档（解包载荷）：[KongTuke-BPLSideload-Batch_6bb845dfe223a23c.ps1](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/KongTuke-BPLSideload-Batch_6bb845dfe223a23c.ps1)
  * 调研语料本地路径：[6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bb845dfe223a23c/6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.ps1)
