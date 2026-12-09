# [sample] Windows_202612_CountLoader_HolidayInvoice_294KB_Xor222_PS1_07d5dae2（2026-12 节假日发票主题 Gamma_Invoice_Holiday_1741.ps1：294 KB XOR-222 解码与 .NET 反射加载器实样）

* **攻击类型**：其他用户行为诱骗（商贸发票主题投递与算术编码反射加载 · Execution / Defense Evasion） · 以年末节假日商业发票文件名诱发执行，脚本内部以仿业务驼峰命名、算术拆分的单字节 `XOR-222` 字符串解码及 `.NET` 运行期方法反射隐匿关键 API，并轮询外部服务探测公网 IP 后在内存中还原并执行载荷
* **活跃时间与地区**：2026-12-05 首次捕获（MalwareBazaar 归档） · 面向 Windows 桌面终端与年终商贸发票主题场景；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `Gamma_Invoice_Holiday_1741.ps1`（Windows PowerShell 明文脚本，实测体积 `294,250` 字节，共 `840` 行，无数字签名）
  * **恶意家族与归类**：情报归档标签 `CountLoader, hollyllluya-vg, ps1`（`CountLoader-PS1`）；无终端权限提示弹窗或网页密码输入界面（原旧档案历史索引曾关联不相关 APT 页面，本地字节未见任何交互界面或 APT 归属证据）
  * **外联侦察端点与伪造标识（已去活）**：公网 IP 查询列表含 `5` 个拼接端点（`hxxps://checkip[.]amazonaws[.]com`、`hxxps://api[.]ipify[.]org`、`hxxps://ipv4[.]icanhazip[.]com`、`hxxps://ifconfig[.]me/ip`、`hxxps://v4[.]ident[.]me`）；内置伪造错误串 `'Error: statusCode 904771'` 与 `'Error: statusCode 932194'`；可见明文不含下阶段 C2 URL
  * **SHA-256**：`07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19`（加密归档 ZIP SHA-256：`06424add5990cc589bba11034b62ab69f065fcf347902ac2552b5a816309df2d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CountLoader-PS1_07d5dae2f7fc_07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CountLoader-PS1_07d5dae2f7fca282.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：年末发票主题投递与 PowerShell 入口触发

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档，攻击者以年终商业发票主题名称 `Gamma_Invoice_Holiday_1741.ps1` 作为投递载体（或通过前置社会工程链路触发），诱导目标终端运行 PowerShell 加载器。
  2. 脚本本体为纯后台执行的 `.ps1` 文件，全文不含任何图形提示框、权限弹窗或诱饵正文文本。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或前置诱骗话术，诱骗标识仅见于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"Gamma_Invoice_Holiday_1741.ps1"`（英语：“Gamma 节假日发票 1741 .ps1”）

#### 阶段 2：算术解码、`.NET` 反射初始化与公网 IP 侦察

* **行为序列与强迫交互**：
  1. 启动后，脚本以看似普通工程命名的辅助函数（`consumeGlobalWrapper`、`toggleTableAsync`、`willManagerSync`）搭配无副作用空循环与正则校验掩盖恶意控制流。
  2. 利用单字节 `XOR-222` 及算术表达式拆分的字节数组（如 `(100+67)`）动态还原 `.NET` 类型名与方法名，并按参数计数经反射筛选调用，确保源码中不出现明文危险类与方法名称。
  3. 函数 `viewAsync` 强制调整安全协议后，以随机打乱顺序向 `5` 个拆字拼接的公网 IP 查询服务发起最多 `9` 轮 HTTPS 请求以获取宿主出口 IP（若全部耗尽则抛出伪造异常 `Error: statusCode 904771`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的对话话术（脚本仅在运行异常分支输出内部伪造状态码 `'Error: statusCode 904771'` 与 `'Error: statusCode 932194'`）。

#### 阶段 3：内嵌字节块解压校验与内存动态执行边界

* **行为序列与强迫交互**：
  1. 脚本主体存储多段高熵编码字节数组并附带 `# session context ref`、`# fallback handler` 等工程注释，运行期经异或还原、流解压及 `32` 字节摘要校验（失败则抛出 `Error: statusCode 932194`）。
  2. 校验通过后将还原出的脚本内容交由通过 `XOR-222` 动态解出的 `iex` 执行，实现无独立二阶段文件落盘的内存执行。
  3. 静态分析边界说明：依据原档案情报，该加载器在下游用于部署多家族载荷（如远控或窃密木马），但具体二阶段载荷与 C2 地址加密封装于字节数组内，静态明文切片无法直接观测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反静态扫描与伪工程结构特征（核验自本地实样 `07d5dae2...ps1`）**：
  * 全脚本长 `294,250` 字节，采用驼峰业务函数名与无副作用空循环干扰控制流图分析，关键字符串及 `iex` 指令均拆分为十六进制/十进制算术表达式并隐藏于静态注释锚点之中（仅列出非功能性结构轮廓与异常标记）：
```text
# 架构轮廓：
# 1. 算术字节解码与 .NET 反射分发（consumeGlobalWrapper / toggleTableAsync / willManagerSync）
# 2. 公网 IP 侦察（viewAsync -> 5 个分段拼接 IP 查询端点，失败抛出 "Error: statusCode 904771"）
# 3. 负载块解密、32 字节校验（失败抛出 "Error: statusCode 932194"）及动态解码指令执行
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：通过“单字节异或 + 算术表达式常量折叠对抗 + `.NET` `GetMethods()` 参数匹配反射 + 冗余无害语句稀释 + 分段字符串外联 IP 侦察”全面规避基于明文敏感关键字（如 `Invoke-Expression`、`System.Net`）的静态特征规则。
  * **防御缓解措施**：严格限制终端未签名 `.ps1` 脚本执行权限；在终端安全与 PowerShell 审计层启用脚本块日志与反恶意软件扫描接口（AMSI）对解码后动态入参进行检测，并对包含高频 `-bxor` 循环解码结合 `.GetMethods()` 反射调用的脚本直接告警阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19/](https://bazaar.abuse.ch/sample/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19/)
  * **SHA-256**：`07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19`（加密归档 ZIP SHA-256：`06424add5990cc589bba11034b62ab69f065fcf347902ac2552b5a816309df2d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/CountLoader-PS1_07d5dae2f7fc_07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/CountLoader-PS1_07d5dae2f7fca282.ps1`
  * **关联本地历史归档路径**：[07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/07d5dae2f7fca282/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.ps1)；[07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/07d5dae2f7fca28238ab5e791cb2a3e1108c9c6698d8236b9a45b1552d593c19.zip)
