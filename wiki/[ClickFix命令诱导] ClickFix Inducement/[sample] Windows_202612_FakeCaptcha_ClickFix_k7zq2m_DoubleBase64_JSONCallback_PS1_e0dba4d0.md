# [sample] Windows 2026-12 FakeCaptcha ClickFix 双层编码与会话回执信标脚本实样（e0dba4d0）

* **攻击类型**：ClickFix 命令诱导 · 剪贴板参数化会话校验与加密回调信标
* **活跃时间与地区**：首次捕获日期 `2026-12-01`（来源：`live_malwarebazaar` 在野单包样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：恶意家族 `FakeCaptcha-ClickFix-PS1`；原始样本名 `k7zq2m.ps1`（`1,129` 字节 PowerShell 回调脚本）；参数化 JSON 会话字段 `idt` 与 `ids`；远端验证回传网关（已去活）`hxxps://swapshome[.]com/verify[.]php`（注：原旧档案误写作 `swappshome[.]com`，实样内层 Base64 字节解码确认为 `swapshome[.]com`）；SHA-256 `e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假人机校验页写入带会话令牌的剪贴板命令

* **行为序列与强迫交互**：
  1. 按归档脉络，假人机校验页面（FakeCaptcha）在写入剪贴板命令时动态绑定当前受害会话标识参数，随后引导用户在 Windows 运行框（`Win + R`）粘贴并携带命令行参数拉起 `k7zq2m.ps1`。
  2. 本单包样本为终端侧执行的回执信标脚本本体，不包含前端网页 DOM 与诱饵页面交互文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本单包样本不含前端诱饵页面文本）。

#### 阶段 2：嵌套双层编码解码与传输协议适配

* **行为序列与强迫交互**：
  1. `k7zq2m.ps1` 启动后先接收外部传入的位置参数数组，对内嵌长字符串执行 UTF-16LE Base64 解码并在内存中求值展开核心逻辑。
  2. 展开后的脚本主动关闭进度提示并启用 TLS 1.2 安全传输协议位标志，再对内层 ASCII Base64 字符串二次解码还原出验证端点 `hxxps://swapshome[.]com/verify[.]php`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全流程静默在后台内存解码，无界面回显）。

#### 阶段 3：会话令牌回传与服务端二次验证激活

* **行为序列与强迫交互**：
  1. 脚本将接收到的两个命令行参数分别组装为 JSON 结构的 `idt` 与 `ids` 字段，并通过 `Net.WebClient` 以 HTTP `POST` 方式向验证网关回传本次钓鱼会话凭据。
  2. 网络请求外层包裹空异常捕获逻辑，确保即便网关超时或不可达也不在终端弹出错误中断提示，防止引起用户警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：按需下发二阶段窃密载荷边界

* **行为序列与强迫交互**：
  1. 服务端凭 `idt`/`ids` 核验当前运行实例源自真实网页会话而非沙箱离线重放后，方可触发后续二阶段载荷下发或页面状态推进。
  2. 注：本 `1,129` 字节单包样本仅承担会话验证信标功能，最终窃密或远控载荷未落盘于本文件中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层异构编码混淆架构**：脚本采用外层 Unicode（UTF-16LE）与内层 ASCII 双重 Base64 嵌套封装回传地址与网络请求代码，规避基于单层文本特征或明文域名的静态扫描规则；实测字节核验确认其真实内层端点为 `hxxps://swapshome[.]com/verify[.]php`。
* **每会话唯一令牌防重放设计**：脚本自身不硬编码二阶段窃密程序，而是强依赖上游剪贴板指令运行时传入的 `idt` 与 `ids` 双参数向验证网关签回回执，使脱离原始网页会话的离线动态沙箱重放难以获取后续载荷。
* **防御缓解要点**：监测由系统运行框或浏览器进程触发、携带多段 Base64 编码及外部位置参数的脚本解释器启动链，并在静态解析阶段执行递归编码剥离以识别隐蔽的 `POST` 回传网关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于 MalwareBazaar 在野单包实样 `k7zq2m.ps1` 的静态逆向重构档案；关联诱骗背景可参见 [ClearFake 仿 Google reCAPTCHA 人机校验弹窗分步图文诱开终端粘贴命令](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClearFake%E4%BB%BFGoogle%20reCAPTCHA%E4%BA%BA%E6%9C%BA%E6%A0%A1%E9%AA%8C%E5%BC%B9%E7%AA%97%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E8%AF%B1%E5%BC%80%E7%BB%88%E7%AB%AF%E7%B2%98%E8%B4%B4%E5%91%BD%E4%BB%A4.md)）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963`）：[bazaar.abuse.ch/sample/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963/](https://bazaar.abuse.ch/sample/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963/)
  * 样本总库归档（原始加密归档）：[FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip`）
  * 样本总库归档（解包载荷）：[FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1`）
  * 调研语料本地路径：[e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e0dba4d04d873773/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1) / [e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip)
