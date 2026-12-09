# [sample] Windows 2026-10 ClearFake 伪装 Electron 归档封装压缩 Python 字节码内存加载实样（729f917a）

* **攻击类型**：ClickFix 命令诱导 · 跨运行时伪装容器封装无文件内存加载器
* **活跃时间与地区**：首次捕获日期 `2026-10-06`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪装 Electron 应用资源包 `app2.asar` 的压缩 Python 字节码加载器（本地归档扩展名 `.js`，实测体积 `534,730` 字节，内层解压后 `628,122` 字节）；关联恶意家族 `ClearFake-FakeASAR-PyLoader`（情报归属 `ACRStealer`）；关键系统接口引用 `ctypes`、`kernel32`、`VirtualProtect`、`CFUNCTYPE`；SHA-256 `729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-FakeASAR-PyLoader_729f917a016d_729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-FakeASAR-PyLoader_729f917a016df231.js`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClearFake 假验证诱导触发多阶段运行时投放

* **行为序列与强迫交互**：
  1. 受害者在 ClearFake 链上合约托管的假人机验证页受骗执行命令行指令后，一阶段加载链将便携式 Python 运行环境及伪装资源文件 `app2.asar` 投递至本地。
  2. 注：本单包实样为后续执行的封装字节码载荷，前端诱导弹窗文案未包含在本文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装合法框架归档格式绕过扩展名审计

* **行为序列与强迫交互**：
  1. 载荷刻意采用 Electron 桌面应用的标准打包后缀 `.asar` 命名（样本库落盘扩展名为 `.js`），试图在应用目录或静态扫描中伪装为常规桌面前端资源文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行时解压反序列化字节码并在内存中展开执行

* **行为序列与强迫交互**：
  1. 一阶段触发 Python 解释器加载该文件后，外层引导代码对内嵌 `gzip` 压缩流解压并反序列化还原 `628,122` 字节的内层字节码对象。
  2. 内层逻辑解析内嵌 PE 文件头关键字段并申请可执行内存保护属性，随后通过原生函数指针包装器直接在解释器进程内存中激活后续模块，全程无需在磁盘落地最终可执行体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：内存激活 ACRStealer 窃取凭据与资产

* **行为序列与强迫交互**：
  1. 内存载荷激活后指向 `ACRStealer` 窃密器，搜集受害者浏览器保存凭据、会话令牌及加密货币钱包扩展数据并回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨文件格式伪装与压缩序列化封装**：
  * 外层文本仅由简短的 `gzip` 与 `marshal` 解压执行引导语及大段二进制字面量构成（实测文件 `534,730` 字节），未包含合法 Electron ASAR 头部结构，成功将 `628,122` 字节的真正内存加载逻辑隐藏于不可直接文本审阅的字节码序列化流中。
* **内层无文件 PE 解析与可读写执行（RWX）切换特征**：
  * 对压缩层被动解压提取出的可读符号证实其内置完整 PE 结构解析符号（如 `0x5A4D`、`SizeOfRawData`、`SizeOfImage`、`VirtualAddress`、`MajorSubsystemVersion`）及基于 `ctypes` 调用 `kernel32` `VirtualProtect` 配合 `CFUNCTYPE` 的内存直接执行机制。
* **防御判定要点**：针对“扩展名或交付名伪装为 `.asar`/`.js` 但头部呈现压缩序列化 Python 字节码特征 + 解释器进程在堆内存触发可执行权限变更”的行为链，可在文件格式魔数校验与进程内存保护监控侧联合阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a`）：[bazaar.abuse.ch/sample/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a/](https://bazaar.abuse.ch/sample/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a/)
  * 样本总库归档（原始加密归档）：[ClearFake-FakeASAR-PyLoader_729f917a016d_729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-FakeASAR-PyLoader_729f917a016d_729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip)
  * 样本总库归档（解包载荷）：[ClearFake-FakeASAR-PyLoader_729f917a016df231.js](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-FakeASAR-PyLoader_729f917a016df231.js)
  * 调研语料本地路径：[729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/729f917a016df231/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.js)
