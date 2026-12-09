# [sample] Windows 2026-11 PureLogsStealer（SWIFT4201.jse 伪扩展明文面向对象代理下载与三路持久化实样 · 907116a7）

* **攻击类型**：其他用户行为诱骗（金融汇款单主题脚本投递、多路持久化驻留与二阶段加载 · Execution / Persistence / Defense Evasion） · 利用仿冒国际银行汇款单命名的 `.jse`（实为明文 JScript）诱骗双击，以面向对象代理结构从裸 IP 拉取 `secured_stub.ps1` 并静默执行，同时建立计划任务、启动快捷方式与用户态自启项三路持久化
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端（瑞士/希腊 IBAN 风格英文金融命名诱饵）；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵脚本与载体**：原始交付名 `Swift4201_24thNovUSD_RW39011_XEI30_MC783901-CH84931019289228_GR8493800.jse`（`7,529` 字节，共 `218` 行；虽使用 `.jse` 扩展名，但文件头魔数为 `0x2866756e` 即明文 `(function () {`，未经过 `JScript.Encode` 编码，无数字签名）
  * **归档家族与情报关联**：`PureLogsStealer-LLM-JSE`（MalwareBazaar 标签：`jse, PureLogsStealer`；注：历史档案曾混挂至 `Lumma Stealer` 事件页，家族与外联路径指向与同日捕获的 `PureLogsStealer` `secured_stub.ps1` 同源）
  * **内嵌网络与驻留指标（已去活）**：二阶段载荷地址 `hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1`（与同日 `3cceaef4` 样本共用同一裸 IP）；落盘目录 `C:\Temp\`（随机 10 位大写 `.ps1`）；计划任务名 `sys`（伪造作者 `Microsoft Corporation`、描述 `Windows System Maintenance Utility`）；自启项名 `SystemHealthMonitor`
  * **SHA-256**：`907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-LLM-JSE_907116a7702a_907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-LLM-JSE_907116a7702a9c15.jse`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SWIFT 汇款单 `.jse` 投递与明文脚本接管

* **行为序列与强迫交互**：
  1. 攻击者以包含日期、金额币种及 `CH`/`GR` 类 IBAN 编号格式的 `Swift4201_24thNovUSD_..._GR8493800.jse` 诱骗企业财务或外贸人员双击打开。
  2. 尽管扩展名为 `.jse`，文件实质为未编码的明文 JScript，Windows Script Host 直接实例化 `new Agent().run()` 启动执行链。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱导话术（脚本内仅在计划任务属性中伪造系统维护组件信息）。

> **【计划任务内部伪造系统组件元数据（核验自实样第 119–120 行）】**
> * `"Windows System Maintenance Utility"` / `"Microsoft Corporation"`（英语，注册计划任务 `sys` 时填入的伪造描述与作者标识：“Windows 系统维护实用工具” / “微软公司”）

#### 阶段 2：面向对象代理下载与隐藏 PowerShell 执行

* **行为序列与强迫交互**：
  1. `Agent` 类初始化文件、Shell 与计划任务服务对象后，调用 `fetchPayload()` 向 `hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1` 发起同步 HTTP GET 请求。
  2. 校验状态码 `200` 后确保 `C:\Temp\` 存在，将内容保存为 10 位随机大写命名的 `.ps1` 文件，并通过隐藏窗口策略（`-nop -ep bypass -windowstyle hidden`）拉起 PowerShell 执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：三路独立持久化驻留与下游载荷边界

* **行为序列与强迫交互**：
  1. 完成首轮拉起后，脚本检查计划任务 `sys` 是否已存在；若未存在，则独立并行执行三项持久化例程：注册延迟启动且禁止电池中断的计划任务 `sys`、在用户启动目录写入随机命名隐藏窗口 `.lnk` 快捷方式、以及写入 `HKCU\...\Run\SystemHealthMonitor` 自启项。
  2. 静态分析边界说明：本 `.jse` 实样仅构成一级投递与持久化骨架，不含密码输入 UI 或内嵌窃密代码；下游 `secured_stub.ps1` 内容需从远端获取或结合同日实样关联评估。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **面向对象规范代码与伪装配置锚点（核验自本地实样 `907116a7...jse`）**：

```javascript
// Fixed configuration values
// Target: hxxp://173[.]231[.]39[.]107/rune/secured_stub[.]ps1 -> C:\Temp\<10-char>.ps1
// PowerShell Switches: -nop -ep bypass -windowstyle hidden
// Persistence Targets: Scheduled Task ("sys", Author="Microsoft Corporation") + Startup .lnk + HKCU Run ("SystemHealthMonitor")
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Persistence / Defense Evasion）**：采用零混淆面向对象（`Agent` 原型方法）编写清晰明文脚本规避高熵检测，以 `.jse` 扩展名迷惑静态类型分类器，并在单一投递器内实现下载执行与三路冗余持久化扇出。
  * **防御缓解措施**：网关与终端规则应对扩展名为 `.jse` 但实为明文 `(function` 头的脚本提高异常权重，并重点检测 WSH 脚本同时访问外网下载 `.ps1`、隐藏运行 PowerShell 及操作计划任务/启动项/Run 键的行为组合。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-LLM-JSE_907116a7702a9c15.jse` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74/](https://bazaar.abuse.ch/sample/907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74/)
  * **SHA-256**：`907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-LLM-JSE_907116a7702a_907116a7702a9c1515ec0c70545ddb8a1dc48d6fd65ebb8e9a7c072edaaa1c74.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-LLM-JSE_907116a7702a9c15.jse`
