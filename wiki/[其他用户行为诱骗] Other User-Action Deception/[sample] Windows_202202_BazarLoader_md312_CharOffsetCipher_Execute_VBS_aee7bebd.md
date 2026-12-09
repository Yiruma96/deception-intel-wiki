# [sample] Windows_202202_BazarLoader_md312_CharOffsetCipher_Execute_VBS_aee7bebd（2022-02-02 BazarLoader 密钥减法加密与内存求值加载器 md-312.vbs 实样）

* **攻击类型**：初始访问 / 执行 / 防御规避 · 社工投递 VBScript 加载器、自定义密钥字符减法加密混淆与无文件内存动态求值
* **活跃时间与地区**：2022-02-02 首次捕获（MalwareBazaar 归档） · 面向 Windows 企业桌面端用户；原档案未披露具体受害国家/地区、感染规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：归档关联原始文件名 `md-312.vbs`（Windows VBScript 脚本，实测 `4,021` 字节，含尾部 `8` 字节 NUL 填充，无代码签名）
  * **恶意家族与情报脉络**：情报归属 `BazarLoader`（`BazaLoader` / `BazarLoader-VBS`）；原档案标注其服务于企业初始入侵（常配合鱼叉邮件或电话回拨社工投递）
  * **网络与界面边界**：外层加密脚本解密前无明文 URL、C2 域名或终端 UI 弹窗文案
  * **SHA-256**：`aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9`（本地加密归档 ZIP SHA-256：`973c4571d4f08ff770c63c4ffc3501c08a37686b81cec9b30ca5c60de1734b28`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/BazarLoader-VBS_aee7bebdcda3_aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/BazarLoader-VBS_aee7bebdcda363c9.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工投递 `md-312.vbs` 脚本加载器

* **行为序列与强迫交互**：
  1. 依据原档案情报描述，攻击者通过鱼叉邮件或电话回拨社工（BazarCall）诱骗企业目标下载并双击执行 `md-312.vbs`。
  2. 本地脚本字节中不含网页登录框、权限提示或社工正文，投递场景与文件名源自原档案及情报归档记录。
* **真实诱骗原话 / 界面文案**：

> **【投递载体文件名（情报归档记录）】**
> * 交付文件名：`"md-312.vbs"`（原档案未披露具体诱骗邮件正文或通话话术）

#### 阶段 2：密钥字符减法还原与双层 `execute()` 内存动态求值

* **行为序列与强迫交互**：
  1. `wscript.exe` 启动运行后，脚本读取首部声明的超长随机字母密钥串，并借助内层 `execute(...)` 初始化整数密文数组。
  2. 随后循环遍历数组元素，逐字节减去对应密钥字符的 ASCII 码值并调用 `chr(...)` 拼接还原二阶段代码串，最终再通过 `execute(...)` 在内存中直接求值执行，避免二阶段明文脚本落地磁盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：二阶段载荷植入与静态分析边界

* **行为序列与强迫交互**：
  1. 依据原档案情报分析，内存还原脚本用于下载并加载 `BazarLoader` 二阶段载荷渗透企业内网。
  2. 静态分析边界说明：本地已完整核验 `4,021` 字节外层 VBS 的密钥减法还原架构，但二阶段载荷仅在运行期内存中生成，静态字节中无明文 C2 地址或后续持久化行为细节，家族定性依据原档案与 MalwareBazaar 标签。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **密钥减法流密码与双层动态求值架构摘要**：
  * 全文 `4,021` 字节（末尾附带 `8` 字节 `0x00` 填充扰动哈希），采用高紧凑度的随机变量名与自定义字符偏移加密（仅描述概念机制，不输出可执行解密载荷）：
```text
结构流程:
  1) 头部长随机字母密钥串变量赋值
  2) execute(...) 动态初始化整数密文数组
  3) 循环逐项解码: 拼接 chr(整数数组元素 - asc(对应密钥字符))
  4) 尾部调用 execute(<还原字符串>) 实现无文件落地内存执行
```
* **架构原理与防御缓解措施**：
  * **架构原理**：借助自定义密钥字符减法流密码与双层 `execute()` 动态求值，彻底隐藏脚本内的网络 URL、系统 API 与执行参数等静态字符串特征。
  * **防御缓解措施**：在企业终端禁用 Windows Script Host（或默认将 `.vbs` 关联至纯文本编辑器而非 `wscript.exe`）；启用脚本宿主 AMSI 动态内存扫描，拦截在运行期通过 `execute()` 解码拼接出外连下载或进程注入指令的脚本行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案依据原样本归档记录及本地落盘 `.vbs` 实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9`）：[https://bazaar.abuse.ch/sample/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9/](https://bazaar.abuse.ch/sample/aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9/)
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/BazarLoader-VBS_aee7bebdcda3_aee7bebdcda363c92fcd012808e98e8da04150163f6f68c54e0b6a0a91342af9.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/BazarLoader-VBS_aee7bebdcda363c9.vbs`
