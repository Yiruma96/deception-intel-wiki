# [sample] Windows 2026-11 PureLogsStealer（Tender Items List 1.62 MB 合成研发词表膨胀与 `MSBuild.exe` 注入加载器实样 · c7fcca61）

* **攻击类型**：其他用户行为诱骗（招投标主题脚本投递、合成代码膨胀规避与防护削弱反射注入 · Execution / Defense Evasion） · 通过大规模无副作用研发词表变量与注释（1.62 MB / 22,548 行）淹没中段核心载荷，运行后尝试以提权计划任务削弱 UAC 与终端安全排除设置，再将嵌入的压缩 .NET 程序集与载荷反射注入 `MSBuild.exe`
* **活跃时间与地区**：2026-11-26 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端（英文招投标询价清单主题文件名）；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵脚本与膨胀结构**：原始交付名 `Tender Items List – RFQ_HD-2026-59554.js`（Windows JScript 明文脚本，`1,619,571` 字节约 `1.62 MB`，共 `22,548` 行，文件头魔数 `0x2f2f2064`；注：历史文件名标签误写为 `162MB`，实测体积为 `1.62 MB`）
  * **归档家族与标签**：`PureLogsStealer-SyntheticJS`（MalwareBazaar 标签：`js, PureLogsStealer`）
  * **运行期落盘与注入目标**：临时辅助脚本 `%APPDATA%\Microsoft\Windows\wycp2zkfjxu.vbs`、`wycp2zkfjxr.cmd`；提权计划任务 `Kngzfhgr`；临时载荷文件 `%TEMP%\lfc3xi2.b64`、`%TEMP%\pc3a3yb.b64`、`%TEMP%\sqxiyn.ps1`；注入宿主 `Microsoft.NET\Framework\v4.0.30319\MSBuild.exe`；反射调用类型 `AIdMb.YvZSR::CYHUq`；无硬编码明文 URL 与密码框 UI
  * **SHA-256**：`c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-SyntheticJS_c7fcca617e6c_c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-SyntheticJS_c7fcca617e6c4f5f.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：招投标清单命名伪装与超大规模合成词表掩护

* **行为序列与强迫交互**：
  1. 攻击者将载荷封装为商业采购场景的 `Tender Items List – RFQ_HD-2026-59554.js`，诱导企业商务或招采人员双击运行。
  2. 文件首尾共铺设 `11,212` 个无副作用合成变量（`g*`、`zx*`、`kz*` 系列，编号递增至 `g21112`）及 `8,506` 行随机英文研发术语注释，将真正的核心攻击逻辑藏匿于文件深处第 `20,896–22,310` 行，使仅截取首尾片段的静态分析工具完全漏检。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或界面弹窗文案（脚本内不含任何网页或密码输入交互框）。

#### 阶段 2：WMI 与临时提权任务尝试削弱 UAC 与终端安全防护

* **行为序列与强迫交互**：
  1. 进入中段有效逻辑后，脚本先尝试通过 WMI 接口将系统驱动器路径加入 Defender 排除列表。
  2. 随后在用户应用数据目录写入辅助 `.vbs` 与 `.cmd` 文件，借助一次性高权限计划任务试图禁用 UAC 相关系统策略并将系统盘与本地应用数据目录写入终端安全排除范围及调整样本上报设置，随后删除该计划任务痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：占位符替换解压与 `.NET` 反射注入 `MSBuild.exe`

* **行为序列与强迫交互**：
  1. 脚本将中段内嵌的两组大规模加密数据数组（`Xl`、`Xp`）分别写入 `%TEMP%\lfc3xi2.b64` 与 `%TEMP%\pc3a3yb.b64`，同时生成 `%TEMP%\sqxiyn.ps1`。
  2. 随后拉起 32 位 `SysWOW64` 目录下的 `powershell.exe` 绕过策略执行该脚本：先将字符数组中的 `? ? ? ` 占位序列还原为 `A`，经 Base64 与 Deflate 流解压出 .NET 加载器程序集与二阶段二进制载荷，最终通过反射调用向 `MSBuild.exe` 注入执行（依据 MalwareBazaar 情报指向 `PureLogsStealer`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **首尾合成研发词表膨胀特征（核验自本地实样 `c7fcca61...js` 第 1–13 行）**：

```javascript
// da51 e83sj1q
// rxp9 slep4mw
// a6o5 uqy6ezr
// uzjc fxgiwcx
// port psf grid score video color 936
var g2 = "commit patch byte 309";
var g3 = "field type 662";
// token pixel 723
// bin event 612
// mode string area deploy 360
var zx7 = [34, 1, 17].join('-');
// user buffer handle system 829
var g9 = "query 773";
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Defense Evasion）**：结合“低熵研发词表代码膨胀（规避头尾采样与高熵阈值）+ 问号空格占位符干扰 Base64 特征串 + WMI/计划任务防护削弱 + 32 位 PowerShell 反射注入系统白进程 `MSBuild.exe`”形成复合抗检测设计。
  * **防御缓解措施**：静态扫描引擎必须执行**死变量剪枝与全量上下文扫描**，不可仅采样文件首尾片段，剔除未引用变量与注释后即可直接暴露中段 `ActiveXObject`、`schtasks` 与反射注入链；终端防护应对 `wscript.exe` 批量创建临时 `.vbs`/`.cmd`/`.ps1` 并修改防护排除策略或注入 `MSBuild.exe` 的行为实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-SyntheticJS_c7fcca617e6c4f5f.js` 全量静态扫描核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299/](https://bazaar.abuse.ch/sample/c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299/)
  * **SHA-256**：`c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-SyntheticJS_c7fcca617e6c_c7fcca617e6c4f5f28ff49c68f3cd25087690ebe7d0f2e82774f30661b704299.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-SyntheticJS_c7fcca617e6c4f5f.js`
