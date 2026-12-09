# [sample] Windows_202611_ValleyRAT_BrandedKeywordsLegalThreat_WinRM_WebDAVSSL_LNK_21f3323a（2026-11-19 冒充商标侵权法务通知利用系统脚本代理与 WebDAV 远控投递 LNK 实样）

* **攻击类型**：其他用户行为诱骗 · 法务合规恐吓诱饵、系统管理脚本代理执行与远程 WebDAV 双步加载（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-19 首次捕获（MalwareBazaar 归档） · 面向电商广告投放与企业市场部人员的英文法务恐吓投递；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `Unauthorized Use of Branded Keywords.lnk`（Windows 快捷方式，实测 `2,013` 字节） · 恶意家族标注 `ValleyRAT` / `ValleyRAT-WinRM-WebDAV-LNK` · 远程 WebDAV 主机与路径（已去活）：`lai[.]windows22[.]help`（通过 `@SSL\webdav` 访问 `1[.]txt` 与 `14lai[.]cmd`） · 样本 SHA-256：`21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8`（归档 ZIP SHA-256：`eb6fb9e20ffa774a42d857d58134c9b1662efdff1d869fbaf1ba04d8c65baa4a`，`1,003` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-WinRM-WebDAV-LNK_21f3323a56b7_21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-WinRM-WebDAV-LNK_21f3323a56b72357.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商标侵权法务恐吓诱饵投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者将快捷方式文件命名为 `Unauthorized Use of Branded Keywords.lnk`，制造品牌关键词违规使用的法务追责压力，诱导收件人双击查验。
  2. 快捷方式借助系统图标掩饰真实脚本代理行为，样本内部不包含假密码框或权限授权弹窗。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"Unauthorized Use of Branded Keywords.lnk"`（英语：“未经授权使用品牌关键词.lnk”）

#### 阶段 2：系统管理脚本代理避检启动

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，并未直接调用常见命令终端或脚本解释器，而是将执行目标指向系统内置的远程管理批处理工具（`winrm.cmd`）。
  2. 在参数字段利用命令分隔符与转义字符拆分关键字，借助内置脚本的命令行上下文绕过直接进程名监测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程 WebDAV 诱饵展示与脚本调用

* **行为序列与强迫交互**：
  1. 代理命令行通过加密 WebDAV 共享路径指向 `lai[.]windows22[.]help` 下的远程目录。
  2. 执行链同步采取“前台掩护 + 后台加载”机制：一方面打开远程文本 `1.txt` 作为合规通知诱饵稳住用户，另一方面同步调用同目录下的远程批处理 `14lai.cmd`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（远端 `1.txt` 内容未随本地 `.lnk` 落盘）。

#### 阶段 4：后续远控载荷植入边界

* **行为序列与强迫交互**：
  1. 依据原档案情报关联，远程批处理进一步用于部署 `ValleyRAT` 远控木马以实施端侧控制与凭据窃取。
  2. 静态核验边界：本地归档仅包含 `2,013` 字节的 `.lnk` 入口文件，远程 `1.txt` 与 `14lai.cmd` 载荷未落盘，远控阶段细节属外部情报归因。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **合法工具代理与字符拆分**：以系统自带管理脚本充当间接命令执行桥梁，并在参数中插入转义符破坏明文命令关键词匹配。
  * **WebDAV UNC 远程无落地拉取**：将二阶段文本诱饵与执行脚本托管于支持 HTTPS 的 WebDAV 共享路径，降低常规本地文件下载监测可见性。
* **防御缓解措施**：
  * 严控外部渠道接收的 `.lnk` 文件执行，在终端策略中禁止系统辅助脚本作为快捷方式目标并禁用非授权出站 WebDAV（WebClient 服务）远程执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8/](https://bazaar.abuse.ch/sample/21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8/)
  * **完整 SHA-256**：`21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8`（`2,013` 字节；原始归档 ZIP SHA-256：`eb6fb9e20ffa774a42d857d58134c9b1662efdff1d869fbaf1ba04d8c65baa4a`，`1,003` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT-WinRM-WebDAV-LNK_21f3323a56b7_21f3323a56b723576e2ea8448cfee03bac2ab3e20a531ca9f6999dc00b8017b8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT-WinRM-WebDAV-LNK_21f3323a56b72357.lnk`
