# [APT] Cobalt集团冒充欧洲央行与国际清算及反病毒厂商发送高仿邮件诱导银行员工点击文档加载CobInt后门案

* **攻击类型**：金融类 APT 攻击 · 形似域名（Lookalike Domain）高仿反欺诈/清算鱼叉邮件、ThreadKit/远程关系对象漏洞文档投递与隐蔽模块化侦察加载器（CobInt）
* **活跃时间与地区**：2018年初–2018年9月（2018年初起使用 CobInt；2018年5月 Group-IB 披露并命名后一度停用，2018年7月恢复投递；Proofpoint 观测并披露 2018年8月2日、8月14日、8月16日及9月4日四波集中攻击） · 面向俄语区及欧洲金融机构与支付清算领域（冒充 Interkassa、SEPA、Alfa Bank、Raiffeisen Bank）
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：Cobalt Gang（Cobalt Group）；C 语言编写的模块化下载器 `CobInt`（内部 DLL 名 `int.dll`），部分战役同步投递 `More_eggs` 下载器与 `ThreadKit` 漏洞构建器
  * **高仿发件/下载域名**：`inter-kassa[.]com`（`denis[@]inter-kassa[.]com`）、`sepa-europa[.]com`、`sepa-europa[.]info`、`sepa-europa[.]eu`、`sepacloud[.]eu`、`sepa-cloud[.]com`、`aifabank[.]com`、`aifa-bank[.]com`、`ralffeisen[.]com`、`raifeisen[.]co`、`outlook-368[.]com`
  * **C2 域名**：`ibfseed[.]com`、`rietumu[.]me`、`click-alfa[.]com`、`activrt[.]com`
  * **利用漏洞**：`CVE-2017-8570`、`CVE-2017-11882`、`CVE-2018-0802`、`CVE-2018-8174`
  * **核心样本 SHA-256**：
    * 8月2日宏文档 `Document00591674.doc`：`6ca3fc2924214dbf14ba63dde2edb1e5045a405c3370a624c1bb785f1dc0e8ff`；CobInt 一阶段：`5859a21be4ca9243f6adf70779e6986f518c3748d26c427a385efcd3529d8792`
    * 8月14日 ThreadKit 文档 `sepa rules.doc`：`0367554ce285a3622eb5ca1991cfcb98b620d0609c07cf681d9546e2bf1761c4`；CobInt 一阶段：`dad7b4bfe0a1adc5ca04cd572f4e6979e64201d51d26472539c0241a76a50f28`；CobInt 二阶段：`2f7b5219193541ae993f5cf87a1f6c07705aaa907354a6292bc5c8d8585e8bd1`；截图模块：`1fc24f89f1d27addd422c99a163cedc97497b76b5240da3b5f58096025bbe383`
    * 8月16日 ThreadKit 文档 `fraud_16082018.doc`：`eb9d34aba286471a147488ea82eec9902034f9f1cf75c4fa1c7dd40815a493d8`；CobInt 一阶段：`8263e0db727be2660f66e2e692b671996c334400d83e94fc0355ec0949dce05c`
    * 9月4日漏洞文档：`5d29b89e9ee14261c1b556bbc66650488b590f311173aef641e178ba735e6e0d`；CVE-2018-8174 VBS：`9c0ddfcfb8d1e64332fa7420f690e65a6c4ecbeef6395f4c7645da51098962cc`；进程枚举模块：`ab73ad1ef898e25052c500244a754aa9964dff7fd173b903d1230a9e8d91596f`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒金融与支付机构域名发送高紧迫度反欺诈/清算鱼叉邮件（Delivery）

* **行为序列与强迫交互**：
  1. **2018年8月2日（冒充支付聚合平台 Interkassa）**：攻击者注册形似域名 `inter-kassa[.]com`（发件地址 `denis[@]inter-kassa[.]com`），以“涉嫌欺诈”为由向目标投递含双链接的鱼叉邮件，分别引导至 `More_eggs` 宏文档（`outlook-368[.]com`）及伪装 `.jpg`/`.scr` 链接的 CobInt 一阶段可执行程序（`sepa-europa[.]eu`）。
  2. **2018年8月14日（冒充单一欧元支付区 SEPA）**：使用 `sepa-europa[.]com` 与 `sepa-europa[.]info` 发送主题为通知函件的邮件，附带命名为 `sepa rules.doc` 的 ThreadKit 漏洞文档，部分邮件直接内嵌伪装文档图片或屏保文件（`document_78219.jpg` / `document_78219.scr`）的下载 URL。
  3. **2018年8月16日（冒充阿尔法银行 Alfa Bank）**：注册形似域名 `aifabank[.]com`（用 `i` 替换 `l`）并盗用 Alfa Bank 官方品牌视觉标识，以“反欺诈控制”“交易拦截”等紧急风控通知名义发送邮件，诱导点击 `aifa-bank[.]com` 下的 `fraud_16082018.doc` 下载链接。
  4. **2018年9月4日（冒充瑞福森银行 Raiffeisen Bank）**：注册 `ralffeisen[.]com`（用 `l` 替换 `i`）以“欺诈交易”“电汇欺诈”和“数据核查请求”为主题发送邮件，附带植入外部关系对象的 Word 文档。
* **真实诱骗原话 / 界面文案**：

> **【8月2日 Interkassa 仿冒邮件主题】**
> * `"Подозрение на мошенничество"`（“涉嫌欺诈”）
>
> **【8月14日 SEPA 仿冒邮件主题与附件名】**
> * 邮件主题：`"notification"`（“通知”）、`"letter"`（“信函”）、`"message"`（“消息”）、`"notice"`（“通告”）
> * 附件文件名：`"sepa rules.doc"`（“SEPA 规则.doc”）
>
> **【8月16日 Alfa Bank 仿冒邮件主题（含盗用银行品牌视觉）】**
> * `"Fraud Control"`（“欺诈控制”）
> * `"Фрауд"`（“欺诈”）
> * `"Предотвращение хищения"`（“防止盗窃”）
> * `"Блокирование транзакций"`（“交易冻结/拦截”）
>
> **【9月4日 Raiffeisen Bank 仿冒邮件主题】**
> * `"Fraudulent transaction"`（“欺诈交易”）
> * `"Wire Transfer Fraud"`（“电汇欺诈”）
> * `"Request for data"`（“数据核查请求”）

#### 阶段 2：点击诱饵链接或打开 Word 附件触发多漏洞利用链（Exploitation）

* **行为序列与强迫交互**：
  1. 受害员工在邮件客户端点击伪装欺诈调查文档的 URL 或直接打开 `sepa rules.doc` 等 Word 附件。
  2. 在 8月14日与8月16日战役中，ThreadKit 构建的 Word 文档尝试触发 `CVE-2017-8570`、`CVE-2017-11882` 或 `CVE-2018-0802`，释放并运行内置的 CobInt 一阶段下载器。
  3. 在 9月4日战役中，Word 文档利用文档关系对象（Relationship Object）向 `hxxps://raifeisen[.]co/invoice/id/305674567` 拉取外部 VBScript，触发 `CVE-2018-8174` 漏洞执行 CobInt 一阶段载荷；而在 8月2日战役中，部分链接直接诱导下载运行伪装为文档/图像的 `.scr` 可执行体，另一分支则要求在下载的 `Document00591674.doc` 中触发宏执行 `More_eggs`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为点击附件/链接后自动触发文档漏洞或外部模板加载）。

#### 阶段 3：三阶段模块化 CobInt 内存加载与 C2 隐蔽轮询（Staged Loading）

* **行为序列与强迫交互**：
  1. **一阶段下载器拉取主模块**：CobInt 一阶段体积小巧，通过 HTTPS 向硬编码的 C2 地址（如 `rietumu[.]me/xaczkajeieypiarll`）发起请求，获取三层加密的响应数据，在内存中解密出二阶段主组件 DLL（`int.dll`）并直接加载执行。
  2. **二阶段建立受害者标识与指令轮询**：主组件采集网卡 MAC 地址哈希与当前进程 ID 生成动态随机加密 URI（作为 `bot ID`），定期通过 HTTPS GET 向 C2 轮询指令，解析伪装为普通 HTML 网页格式的加密下发指令（支持加载执行模块、停止轮询、调用模块注册函数及调整轮询间隔）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧侦察筛选与高价值金融终端精准投毒（Reconnaissance & Follow-on Targeting）

* **行为序列与强迫交互**：
  1. **按需下发内存侦察模块**：C2 下发指令 1，将加密 Shellcode 格式的扩展模块注入当前进程解密为 DLL 并运行，通过主组件提供的回调队列将结果切换为 HTTPS POST 回传。
  2. **屏幕截图与进程列表测绘**：Proofpoint 实测捕获两类核心侦察模块——截取当前桌面实时画面回传 C2，以及枚举终端全部运行进程名称回传 C2，以鉴别该行员终端是否接入银行核心支付/清算系统或具备进一步横向渗透价值，进而决定是否在后续阶段向高价值目标单独投递最终金融木马载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段（Basic Downloader）反分析与载荷解密**：
  * 采用 Windows API 函数名哈希隐藏导入表调用；C2 主机名与 URI 以每样本独立的 4 字节 XOR 密钥加密存储。
  * 通过 HTTPS 下载的二阶段响应体依次经过三层解密：字符替换密码 → Base64 解码 → 同款 4 字节 XOR 解密，最终在内存中展开主 DLL（`int.dll`）。
* **二阶段（Main Component）协议伪装与动态路由**：
  * C2 主机列表以 64 字节硬编码数据块存储并以 64 字节 XOR 密钥解密（支持竖线 `|` 分隔多主机）。
  * 每次轮询 URI 均现场生成：将 MAC 地址哈希、当前进程 ID 与常量 `0x01` 经同一哈希函数运算后，先用随机 4–10 字节密钥异或，再拼接密钥长度与密钥本体并用 64 字节全局密钥二次异或，最后编码为字母串作为请求路径。
  * **HTML 流量伪装**：C2 返回包外层包裹真实感较强的 HTML 标签以混淆流量分析工具与审计人员；解密时剔除所有 HTML 标签、转小写并仅保留 `a-z` 字符，经字符解码后依次使用 64 字节主密钥与尾部动态长度密钥完成双层 XOR 解密，解析出 `Command (BYTE) + Command ID (DWORD) + Command data`。
* **三阶段（Modules）无文件 Shellcode 自解密与网络检测特征**：
  * 下发模块以 Shellcode 形态从指定入口点执行，入口代码先以每模块独立的 4 字节 XOR 密钥自解密为标准 DLL，并通过主组件传入的 `operations` 函数指针注册回调或将加密结果（模块哈希 + 状态码 + 数据 + 随机 32/64 字节密钥的三层加密体）排入下一次 HTTPS POST 轮询队列。
  * Proofpoint ET/ETPRO 披露的恶意 SSL 证书检测规则编号：`2832437`（CobInt Downloader）与 `2832171`（CobInt Module CnC）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cobalt Renaissance: New Attacks on Financial Institutions - Group-IB Blog](https://www.group-ib.com/blog/renaissance)
  * [New modular downloaders fingerprint systems - Part 3: CobInt - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/new-modular-downloaders-fingerprint-systems-part-3-cobint)
