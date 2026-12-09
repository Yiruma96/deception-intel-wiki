# [sample] Windows_202611_XWorm_ReqPO_PInvokeHideConsole_StdinPipe_PolyglotTail_JS_92caaab0（2026-11-30 采购需求单伪装环境变量管道注入与尾部多态加密 JS 实样）

* **攻击类型**：其他用户行为诱骗 · B2B 采购需求单诱导、标准输入管道无参数执行与多态加密尾部加载（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-30 首次捕获（MalwareBazaar 归档） · 面向外贸采购人员的 B2B 需求单投递；具体受害人数与涉案金额未披露
* **涉事软件与样本**：原始交付元数据名 `030 REQ 23ED UHDPO.js`（多态复合脚本，实测 `324,998` 字节，头部约 `4.5 KB` 为明文 JScript、尾部为加密载荷） · 恶意家族标注 `XWorm` / `XWorm-StdinPipe-Polyglot-JS` · 网络 IOC：样本明文头部未暴露硬编码外部 URL · 样本 SHA-256：`92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795`（归档 ZIP SHA-256：`134003ecb06c6e7925b5ef918513458ce9e946742a6c6ef4716577d2d28569bc`，`310,187` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-StdinPipe-Polyglot-JS_92caaab07b29_92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-StdinPipe-Polyglot-JS_92caaab07b292966.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：B2B 采购需求单文件诱骗投递

* **行为序列与强迫交互**：
  1. 依据原档案元数据记录，攻击者使用企业采购单据编号命名方式（`030 REQ 23ED UHDPO.js`）伪装需求文档，诱导采购或业务人员双击查看。
  2. 样本内不包含可视诱导界面、权限提示或假密码输入表单，欺骗作用集中于交付文件名与外部沟通场景。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（原档案元数据记录）】**
> * `"030 REQ 23ED UHDPO.js"`（英语商贸编号：“030 号采购需求单 23ED UHDPO.js”）

#### 阶段 2：环境探测与环境变量中转

* **行为序列与强迫交互**：
  1. 双击后由 `wscript.exe` 解析文件头部约 4.5 KB 的明文 JScript 代码，依次检查 `System32`、`Sysnative` 与 `SysWOW64` 目录定位可用的 PowerShell 解释器。
  2. 脚本将下阶段逻辑写入当前进程的临时环境变量，而不直接在命令行参数中传递可执行语句，从而隐藏核心指令文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：标准输入管道喂码与控制台隐身

* **行为序列与强迫交互**：
  1. 加载器配置进程启动参数并重定向标准输入流，将环境变量中的加密指令直接通过管道送入处于非交互式等待状态的子进程，规避常规命令行进程参数审计。
  2. 解码后的脚本包含以十进制字符数组封装的底层窗口控制调用，用于剥离任务栏图标、隐藏控制台窗口并释放控制台句柄，确保后台执行全程不可见。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：尾部加密分段自解密与远控注入

* **行为序列与强迫交互**：
  1. 子进程读取当前 `.js` 源文件字节流，定位分隔标识后的高熵二进制尾部数据，经单字节异或运算还原内存模块并动态编译加载。
  2. 依据原档案与 MalwareBazaar 情报归属，该多态载荷最终用于内存中启动 `XWorm` 远控木马；因加密尾部为高熵二进制，其明文 C2 配置需动态解密或沙箱运行后提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **对抗架构概念**：
  * **管道隐匿与无窗控制**：结合进程环境变量中转和标准输入流重定向，避免恶意脚本本体暴露于命令行审计日志；通过底层窗口与控制台 API 彻底消除执行态可视化窗口。
  * **复合多态容器**：以文本分隔标记（`EXit /B`）将前端脚本加载器与后端高熵加密二进制拼接于同一文件，实现单文件自包含内存加载。
* **防御缓解措施**：
  * 限制办公终端脚本宿主（`wscript.exe`）运行未签名外部 `.js` 文件，重点监控脚本解释器通过标准输入管道驱动 PowerShell 读取自身文件尾部数据及执行内存动态编译的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本档案记录及本地归档实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795/](https://bazaar.abuse.ch/sample/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795/)
  * **完整 SHA-256**：`92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795`（`324,998` 字节；原始归档 ZIP SHA-256：`134003ecb06c6e7925b5ef918513458ce9e946742a6c6ef4716577d2d28569bc`，`310,187` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm-StdinPipe-Polyglot-JS_92caaab07b29_92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm-StdinPipe-Polyglot-JS_92caaab07b292966.js`
