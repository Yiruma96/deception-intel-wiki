# [sample] APT 2021-08 南亚 Confucius 热点诱饵 Pegasus_List.docm（AES-256 邮件口令加密绕过网关扫描实样）

* **攻击类型**：APT 定向鱼叉攻击（热点地缘监听事件诱饵 + Office AES-256 口令加密 `.docm` 绕过静态网关扫描）
* **活跃时间与地区**：2021-08-17 首次捕获 · 南亚背景 APT 组织面向南亚政军与外交目标定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装诱饵文档 `Pegasus_List.docm`（OLE2 `EncryptedPackage` 加密容器，`171,008` 字节，魔数 `d0cf11e0`）；威胁组织 `Confucius`（孔子），家族标签 `Confucius-EncryptedDocm`；执行组件 `WINWORD.EXE`；SHA-256 `dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Confucius-EncryptedDocm_dacf7868a714_dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Confucius-EncryptedDocm_dacf7868a71440a7.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借 Pegasus 监听泄密热点鱼叉投递加密附件

* **行为序列与强迫交互**：
  1. 攻击者紧贴 2021 年全球关注的“Pegasus 间谍软件泄密名单”事件热点，向南亚政军与外交目标发送钓鱼邮件，声称附件 `Pegasus_List.docm` 包含疑似遭 Pegasus 监听的官员名单。
  2. 为逃避邮件安全网关与终端静态杀软对宏代码的检测，攻击者使用 Office 标准 AES-256 口令加密机制对 `.docm` 文档整体加密封装，使内部宏与正文在静态下完全不可透视。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"Pegasus_List.docm"`
>
> **【原文转述话术】**
> * 邮件以“疑似遭 Pegasus 监听的官员名单”为由诱导下载附件，并在邮件正文中提供文档打开口令，要求收件人手动输入密码解密查看。

#### 阶段 2：邮件口令分离传输绕过网关并诱导手动解密

* **行为序列与强迫交互**：
  1. 因为解密口令随邮件正文下发而非硬编码于文档内，缺乏口令的邮件网关与离线静态扫描器无法解析加密体内部结构，附件得以顺利送达目标收件箱。
  2. 目标人员下载 `Pegasus_List.docm` 后打开文档，在 Microsoft Word 弹出的系统密码输入框中手动填入邮件正文中附带的口令完成解密。
* **真实诱骗原话 / 界面文案**：原文未披露邮件正文中口令文本及具体措辞。

#### 阶段 3：诱导启用宏触发内部恶意执行链

* **行为序列与强迫交互**：
  1. 解密打开带有宏启用能力的 `.docm` 文档后，受害者受“查看绝密监听名单”心理驱使启用宏内容。
  2. 文档内嵌宏开始运行并由 `WINWORD.EXE` 触发后续脚本与进程创建行为。
* **真实诱骗原话 / 界面文案**：原文未披露加密体内部诱饵正文与提示文案。

#### 阶段 4：释放定制窃密后门

* **行为序列与强迫交互**：
  1. 恶意宏向目标主机释放 `Confucius` 定制窃密后门并建立外联通信，持续窃取政军与外交涉密文档及凭据（注：本实样内部宏正文与外联地址受 AES-256 加密保护，无解锁口令时静态下不可直接读取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 `EncryptedPackage` 与加密描述 XML 实证**：样本文件大小为 `171,008` 字节，头部魔数为 `d0cf11e0`（OLE2 容器）。虽然文件扩展名为 `.docm`，但并未直接暴露 OOXML ZIP 结构，而是封装为 Microsoft Office 标准加密容器，其明文 `EncryptionInfo` XML 描述头实测如下：

```xml
<encryption xmlns="http://schemas.microsoft.com/office/2006/encryption" xmlns:p="http://schemas.microsoft.com/office/2006/keyEncryptor/password" xmlns:c="http://schemas.microsoft.com/office/2006/keyEncryptor/certificate">
  <keyData saltSize="16" blockSize="16" keyBits="256" hashSize="64" cipherAlgorithm="AES" cipherChaining="ChainingModeCBC" hashAlgorithm="SHA512" .../>
  ...
  <keyEncryptors>
    <keyEncryptor uri="http://schemas.microsoft.com/office/2006/keyEncryptor/password">
      <p:encryptedKey spinCount="100000" saltSize="16" blockSize="16" keyBits="256" hashSize="64" cipherAlgorithm="AES" cipherChaining="ChainingModeCBC" hashAlgorithm="SHA512" .../>
    </keyEncryptor>
  </keyEncryptors>
</encryption>
```

* **静态盲区与对抗机制**：
  * **高强度口令加密致盲静态扫描**：采用 100,000 轮迭代 SHA-512 密钥派生与 AES-256-CBC 加密，原始二进制可打印字符占比仅 `0.222`，且未含任何明文 URL 或宏代码串。
  * **人机交互解包机制**：攻击者将“打开密码”置于邮件自然语言上下文中，把解密动作转嫁给受害者手动交互，令无上下文的纯文件静态查杀无法触及真实恶意载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2/`
  * 完整 SHA-256：`dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Confucius-EncryptedDocm_dacf7868a714_dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Confucius-EncryptedDocm_dacf7868a71440a7.docm`
  * 语料库离线归档路径：[dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/dacf7868a71440a7/dacf7868a71440a7d7d8797caca1aa29b7780801e6f3b3bc33123f16989354b2.docm)
