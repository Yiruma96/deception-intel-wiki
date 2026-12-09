# [sample] 俄 FSB Turla 关联 Amadey 乌克兰定向脚本 nnas.ps1（内嵌 PE 执行 av.exe 与被黑 WordPress 回传实样）

* **攻击类型**：APT 定向投递 · PowerShell 内嵌 Base64 PE 载荷解码执行与失陷 WordPress 站点隐蔽回传
* **活跃时间与地区**：2024-12-11（首次捕获/归档） · 面向乌克兰目标定向投放（样本标签 `UKR`） · 归属关联俄罗斯联邦安全局（FSB）下属 Turla 借道 `Amadey` 僵尸网络基础设施的渗透行动 · 原文未披露具体发案数量与感染规模
* **涉事软件与样本**：伪装/交付脚本 `nnas.ps1`（597,018 字节，纯文本 PowerShell） · 落地释放可执行文件 `av.exe`（伪装为杀毒扫描器名称，内嵌于脚本的 Base64 PE 载荷，`TVqQAAMAAAAEAAAA...` 开头） · 归属家族 `Turla / Amadey (UKR)` · 回传端点 `hxxps://citactica[.]com/wp-content/wp-login[.]php`（被攻陷的 WordPress 站点伪登录路径） · 无 UI 密码框或凭据钓鱼界面 · SHA-256：`d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla_Amadey_(UKR)_d7e528b55b2e_d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla_Amadey_(UKR)_d7e528b55b2eeb67.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借犯罪僵尸网络基础设施定向投放自包含脚本

* **行为序列与强迫交互**：
  1. 攻击者依托 `Amadey` 犯罪僵尸网络或定向投递通道，向乌克兰相关目标终端下发体积为 597,018 字节的 PowerShell 脚本 `nnas.ps1`。
  2. 脚本自身不依赖外部二阶段下载拉取 PE 文件，而是将完整 Windows PE 载荷以超长 Base64 字符串形式直接硬编码嵌入脚本正文头部。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：本地静默解码释放并执行伪装安全组件 `av.exe`

* **行为序列与强迫交互**：
  1. 脚本启动后先采集当前工作目录文件列表，随后调用 `.NET` Base64 解码方法还原内嵌的 `MZ/PE` 二进制流，并以字节流方式写入当前路径下的 `av.exe`。
  2. 脚本随即直接拉起 `./av.exe` 并重定向捕获其全部标准输出与错误流，同时在执行前后再次枚举目录状态，用以核验落地运行产物。
  3. 整个执行过程在命令行后台静默完成，不含任何模拟杀毒界面、系统弹窗或登录密码框交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪装 WordPress 登录接口实施隐蔽数据回传

* **行为序列与强迫交互**：
  1. 脚本将内嵌载荷解码状态、执行前后的目录枚举信息以及 `./av.exe` 的全部回显输出拼接打包，并再次编码为 Base64 字符串。
  2. 脚本通过 HTTPS POST 请求将编码后的结果发送至被攻陷的 WordPress 网站接口 `hxxps://citactica[.]com/wp-content/wp-login[.]php`，借助常见 CMS 登录路径名混淆出站回传流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层 PowerShell 脚本静态结构（实样 `d7e528b5...ps1`，597,018 字节）**：
  * 脚本主体由超大单行 Base64 PE 编码串与尾部调度逻辑组成；解码前段可见标准 Windows PE 魔数头（`TVqQAAMAAAAEAAAA` 对应 `MZ` 头），外层脚本逻辑结构摘要如下：
```text
1. 目录基线采集：执行 Get-ChildItem 获取当前目录初始状态
2. 载荷还原落地：解码硬编码 Base64 字节流并写入本地文件 'av.exe'
3. 进程执行采集：触发 .\av.exe 并重定向全量输出（*>&1）与后续目录快照
4. 伪装路径回传：拼接输出编码为 Base64 后 POST 至 https://citactica[.]com/wp-content/wp-login[.]php
```
* **静态对抗与分析边界特征**：
  * **大体积内嵌二进制规避落地前检出**：将完整 PE 载荷编码为近 597 KB 内联字符串封装在 `.ps1` 中，使目标文件落地前仅表现为纯文本脚本。
  * **伪装 CMS 后台路径的数据回传**：将回传端点刻意部署于 `/wp-content/wp-login.php` 路径下，借用 WordPress 登录页命名特征掩护常规数据外传。
  * **分析边界说明**：本地静态核验仅覆盖外层 `nnas.ps1` 明文脚本；内嵌 `av.exe` 二进制载荷尚未展开动态/反编译分析，其内部具体窃密模块及最终家族归属依据外部关联情报判定。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla_Amadey_(UKR)_d7e528b55b2e_d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla_Amadey_(UKR)_d7e528b55b2eeb67.ps1`
