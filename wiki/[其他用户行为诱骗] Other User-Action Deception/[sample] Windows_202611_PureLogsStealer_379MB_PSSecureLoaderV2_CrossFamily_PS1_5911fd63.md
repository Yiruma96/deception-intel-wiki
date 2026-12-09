# [sample] Windows 2026-11 PureLogsStealer（3.79 MB secured_stub.ps1 跨家族 PS Secure Loader v2 AES 加密加载器实样 · 5911fd63）

* **攻击类型**：其他用户行为诱骗（加密 PowerShell 加载器存根与内存解密执行 · Execution / Defense Evasion） · 通过长达 3.79 MB 的 Base64 Here-String 容器封装加密二阶段载荷，利用标准 .NET AES-CBC 解密管线在内存中还原脚本并直接送入 `Invoke-Expression` 执行
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档） · 面向 Windows 终端；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **加密加载器存根**：原始交付名 `secured_stub.ps1`（`3,798,663` 字节约 `3.79 MB`，共 `48,762` 行，文件头魔数 `0x0d0a233d`；注：历史档案文件名标签误写为 `379MB`，实际体积为 `3.79 MB`）
  * **归档家族与跨家族模板关联**：`PureLogsStealer-PSSecureLoaderV2`（MalwareBazaar 标签：`ps1, PureLogsStealer`）；其顶部横幅 `# PS Secure Loader - Advanced Decryption Engine v2` 与尾段解密骨架与历史记录的 `AveMariaRAT`（`3e1a9d84`）加壳模板一致，体现商业 Crypter 跨家族复用特征
  * **网络与交互边界**：明文脚本层未暴露硬编码 URL、域名或任何密码输入界面，真实窃密载荷密封于加密块内
  * **SHA-256**：`5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-PSSecureLoaderV2_5911fd63541c_5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-PSSecureLoaderV2_5911fd63541c3032.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游投递链拉起加密加载器存根

* **行为序列与强迫交互**：
  1. 攻击者经上游钓鱼脚本（如同期 `173[.]231[.]39[.]107` 托管的同源 `secured_stub.ps1` 拉取链）或社工快捷方式在终端落盘并触发 `secured_stub.ps1`。
  2. 脚本开篇使用标准化横幅声明 `# PS Secure Loader - Advanced Decryption Engine v2`，无交互式弹窗或文档伪装正文。
* **真实诱骗原话 / 界面文案**：原文未披露投递期具体话术（本地 `.ps1` 实样自身不包含用户可见界面文案）。

#### 阶段 2：巨型 Here-String 容器解码与 AES-CBC 内存解密

* **行为序列与强迫交互**：
  1. 脚本主体（第 7–48,670 行）由 `$encryptedPayload`（约 3.79 MB）、`$cryptoKeyMaterial` 与 `$initializationVector` 三个多行字符串块组成。
  2. 运行期先通过容错 Base64 解码函数规范化空白符、URL 安全字符及填充位，再借助 `System.Security.Cryptography.Aes`（CBC 模式、PKCS7 填充）配合内存流完成载荷解密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`Invoke-Expression` 无文件执行与窃密归因边界

* **行为序列与强迫交互**：
  1. 解密得到的 UTF-8 明文脚本经非空校验后，直接送入 `Invoke-Expression` 在当前 PowerShell 进程内存中执行。
  2. 静态分析边界说明：本实样明文部分仅暴露 `PS Secure Loader v2` 解密框架，未见具体凭据窃取函数或外联 C2；`PureLogsStealer` 归属来自 MalwareBazaar 情报归档，完整窃密能力需在隔离环境解密后核验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密加载器头部与数据容器结构标识（核验自本地实样 `5911fd63...ps1`）**：

```powershell
#==================================================
# PS Secure Loader - Advanced Decryption Engine v2
#==================================================

# Define cryptographic data containers
$encryptedPayload = @'
<~3.79 MB Base64 ciphertext block (lines 8–48661)>
'@
$cryptoKeyMaterial = @'
...
'@
$initializationVector = @'
...
'@
```

* **静态对抗机制与防御要点**：
  * **架构原理（Execution / Defense Evasion）**：采用标准化商业/共享加壳模板将多兆字节恶意载荷整体加密封装于 PowerShell Here-String 中，通过分离存储密文、密钥与 IV 并在纯内存完成 AES-CBC 解密与 `Invoke-Expression` 执行，使静态文本扫描无法直接读取下游载荷 IOC。
  * **防御缓解措施**：静态检测策略可直接基于加载器模板特征（`# PS Secure Loader` 横幅、兆字节级 Base64 Here-String 与内存 AES 解密后接入 `Invoke-Expression` 的结构模式）进行跨家族统一拦截；终端行为监控需对 PowerShell 脚本执行大体积内存解密求值动作触发阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureLogsStealer-PSSecureLoaderV2_5911fd63541c3032.ps1` 静态结构核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219/](https://bazaar.abuse.ch/sample/5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219/)
  * **SHA-256**：`5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureLogsStealer-PSSecureLoaderV2_5911fd63541c_5911fd63541c30322daa6b9018ad2579f97213f76a3d2af6bfb82c6345dad219.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureLogsStealer-PSSecureLoaderV2_5911fd63541c3032.ps1`
