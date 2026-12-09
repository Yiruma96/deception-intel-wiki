# [sample] APT 2023-09 朝鲜 ScarCruft（APT37）12.9 KB 极简编译帮助陷阱 1.chm（内嵌 /Start.html 实样）

* **攻击类型**：APT 定向鱼叉攻击（极简编译帮助文件 `.chm` 与系统组件 `hh.exe` 隐蔽执行链路）
* **活跃时间与地区**：2023-09-05 首次捕获 · 朝鲜关联威胁组织针对涉朝目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装载体 `1.chm`（Windows 编译帮助文件 `chm`，`12,915` 字节，魔数 `4954534603000000` / `ITSF` v3，编译器标识 `HHA Version 4.74.8702`）；威胁组织 `ScarCruft`（`APT37` / `InkySquid`），家族标签 `ScarCruft-APT37-CHM`（情报关联后门 `RokRAT`）；内部路径 `/Start.html`、`/Table of Contents.hhc`；执行组件 `hh.exe`；SHA-256 `b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ScarCruft-APT37-CHM_b31b89e646de_b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ScarCruft-APT37-CHM_b31b89e646de6e9c.chm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼邮件压缩包投递极简 CHM 附件

* **行为序列与强迫交互**：
  1. 攻击者通过鱼叉钓鱼邮件向目标投递包含 `1.chm` 的压缩包附件，利用编译帮助文件绕过 Office 宏默认禁用的限制。
* **真实诱骗原话 / 界面文案**：

> **【投递样本文件名】**
> * `"1.chm"`

#### 阶段 2：诱导双击激活系统组件 `hh.exe`

* **行为序列与强迫交互**：
  1. 目标用户解压并双击 `1.chm` 后，Windows 系统默认启动可信帮助程序 `hh.exe` 解析 `ITSF` 容器并加载首页 `/Start.html` 及目录 `/Table of Contents.hhc`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`/Start.html` 正文受 LZX 流压缩，未解压前无法直接读取明文）。

#### 阶段 3：静默触发内嵌脚本执行链

* **行为序列与强迫交互**：
  1. `hh.exe` 渲染 `/Start.html` 时，静默触发其中嵌入的脚本或控件执行链，借助系统帮助查看器权限向外部发起命令调用或载荷拉取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拉取 `RokRAT` 或云盘回连间谍载荷

* **行为序列与强迫交互**：
  1. 根据 ScarCruft（APT37）CHM 鱼叉行动归因，该执行链用于向目标主机拉取并部署 `RokRAT` 等通过合法云盘回连的间谍载荷以窃取主机敏感信息（注：具体控制端域名与内嵌脚本需解压 `MSCompressed` LZX 流或动态执行后进一步提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 `ITSF` 容器与 `LZXC` 压缩边界（本地实样实测）**：样本全长仅 `12,915` 字节（12.9 KB），与同期朝鲜其他组织（如 Kimsuky）常用的 12–16 KB 极简 CHM 武器化体积高度一致。文件头及内部目录实测结构如下：
  * **容器魔数与版本**：`4954534603000000`（`ITSF` v3）与 `ITSP` / `PMGL` 目录节；
  * **编译工具指纹**：`HHA Version 4.74.8702`；
  * **内部资源索引**：明文目录表包含 `/Start.html`、`/Table of Contents.hhc` 及 `/#SYSTEM`、`/#TOPICS`、`/#URLSTR`、`/#URLTBL` 等标准索引节；
  * **压缩流封装**：真实页面内容存储在 `::DataSpace/Storage/MSCompressed/Content`（`LZXC` 算法压缩流），导致未解压状态下原始文件可打印字符占比仅 `0.162`，常规静态字符串提取无法直接获取 `/Start.html` 内的脚本正文与外联 URL。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a/`
  * 完整 SHA-256：`b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ScarCruft-APT37-CHM_b31b89e646de_b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ScarCruft-APT37-CHM_b31b89e646de6e9c.chm`
  * 语料库离线归档路径：[b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b31b89e646de6e9c/b31b89e646de6e9c5cbe21798e0157fef4d8e612d181085377348c974540760a.chm)
