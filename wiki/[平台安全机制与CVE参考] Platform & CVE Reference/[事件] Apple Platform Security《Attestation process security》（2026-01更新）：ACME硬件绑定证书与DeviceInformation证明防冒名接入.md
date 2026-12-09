# [事件] Apple Platform Security《Attestation process security》（2026-01更新）：ACME硬件绑定证书与DeviceInformation证明防冒名接入

* **攻击类型**：高危权限诱导 · 企业客户端证书窃取与跨机冒名接入对抗边界分析（Secure Enclave 硬件绑定证明与 ACME/`DeviceInformation` 验证流程）
* **活跃时间与地区**：2026 年 1 月 28 日（Apple 官方文档最新更新日期） · 全球企业与教育机构 Apple 设备管理生态（原文为平台安全规范文档，未披露具体发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple 管理式设备证明（Managed Device Attestation）密码学组件（Secure Enclave、`attested key` 硬件绑定证明密钥、ACME `device-attest-01` 挑战令牌、`DeviceInformation` 证明与 `DeviceAttestationNonce`、User Identity Key `UIK`、Silicon Identity Key `SIK`、`ucrt` 与 `scrt` 证书、引导固件度量 `sepOS`、LLB Image4 清单与 OS Image4 清单、ECID/ChipID/UDID 及 Mac `LocalPolicy`）；对抗对象为试图窃取企业客户端证书并在外部主机离线复用的窃密软件与冒名接入攻击（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统证书窃取诉求与 Secure Enclave 硬件绑定密钥生成

* **行为序列与强迫交互**：
  1. 在面向企业终端的窃密攻击中，恶意程序在通过社工安装或伪造登录弹窗攻陷终端并获取用户凭据后，传统目标之一是从本地钥匙串导出企业 VPN、Wi-Fi 或内网身份客户端证书及私钥，以便带回攻击者主机冒名接入企业内网。
  2. 依据 Apple 2026 年 1 月更新的《Attestation process security》规范，当 ACME 配置指定使用硬件绑定密钥（hardware-bound key），或设备管理服务请求 `DeviceInformation` 证明时，操作系统会直接向安全隔区（Secure Enclave）请求生成硬件绑定证明密钥（`attested key`）。
  3. 在 ACME 证明场景下，该硬件绑定密钥直接成为签发客户端证书身份的一部分；在 `DeviceInformation` 证明场景下，该密钥由操作系统请求生成，并在该次设备注册（enrollment）的整个生命周期内持续复用于后续所有 `DeviceInformation` 证明请求。由于私钥受 Secure Enclave 硬件绑定保护，窃密软件无法将证书私钥导出并在其他机器上独立复刻使用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：防重放新鲜度代码注入与 Secure Enclave 启动度量封装

* **行为序列与强迫交互**：
  1. 在证明请求阶段，操作系统向 Secure Enclave 发起硬件证明请求，明确指定待证明密钥（`attested key`）、用于防重放的新鲜度代码（freshness code）以及待证明的设备属性清单。其中，`DeviceInformation` 证明使用管理服务查询中下发的 `DeviceAttestationNonce` 作为新鲜度代码，而 ACME 证明则使用 `device-attest-01` 挑战所提供令牌（token）的 SHA-256 哈希值作为新鲜度代码。
  2. 若 Secure Enclave 无法解封（unwrap）对应的 `attested key`，安全隔区会直接拒绝生成硬件证明，从而从硬件底层确保该密钥专属于当前特定的 Secure Enclave，且所有待证明属性均与该密钥强绑定。
  3. 验证通过后，Secure Enclave 将主板标识符、证明密钥公钥、引导阶段计算并锁存于硬件寄存器（与 Sealed Key Protection 机制类似）的软件组件哈希（涵盖 Secure Enclave 固件 `sepOS`、绑定于低级引导加载程序 LLB 且度量所有其他系统配对固件的 Image4 清单，以及度量全部操作系统配对固件的操作系统 Image4 清单）、设备专属字段（如 ECID 与 ChipID）、Mac 设备上的 `LocalPolicy` 详情以及新鲜度代码，一并封装入自定义二进制结构并使用用户身份密钥（UIK）完成签名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Apple 证明服务器追溯激活与出厂制造链核验真伪

* **行为序列与强迫交互**：
  1. 操作系统将硬件证明发送至 Apple 证明服务器后，服务端执行严格的多级密码学核验：首先验证 UIK 签名，若签名无效则直接拒绝签发；随后在 Apple 激活记录中检索与 UIK 公钥对应的 `ucrt` 证书，再通过 `ucrt` 索引对应设备在出厂制造阶段基于芯片身份密钥（Silicon Identity Key, `SIK`）签发的 `scrt` 证书（`SIK` 由 Secure Enclave 生成且公钥在出厂时采集，贯穿设备终身作为唯一硬件标识）以调取设备原始制造记录。
  2. 证明服务器校验硬件证明中的主板等硬件组件标识符是否与制造记录一致，原样写入未经校验的新鲜度代码，并根据请求对比 `sepOS`、LLB 与主操作系统镜像的计算哈希与官方构建记录数据库（若匹配则写入官方版本号，不匹配则省略对应 OID 或留空），同时由 ECID 与 ChipID 计算 UDID，并在 Mac 场景下从 `LocalPolicy` 提取请求的 OID 值。
  3. 最终结果是：若 Apple 证明服务器无法确认请求源自真实正品 Apple 硬件及对应可信启动链，将直接拒绝签发证明证书（所签发证明证书的公钥严格匹配 `attested key`）；企业设备管理服务或 ACME 服务端据此可彻底拦截外部设备或模拟器伪造的冒名接入请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨机冒名封堵后的本机代理与远控转移风险防控

* **行为序列与强迫交互**：
  1. 在基于 ACME 硬件绑定密钥与 `DeviceInformation` 硬件证明的企业环境内，即使终端遭遇窃密软件入侵，攻击者也无法把企业客户端证书私钥“打包带走”在外部环境冒名接入内网或伪造设备合规状态。
  2. 当离线证书复用与跨机冒名接入受阻后，已攻陷终端的攻击者往往被迫留在失陷本机内部，转而尝试建立恶意反向代理、非授权内网隧道或诱导用户保持远程控制通道，借用本机已认证的硬件密钥上下文访问敏感资源。因此端侧防御在推行 ACME 硬件绑定证书的同时，需重点监控失陷终端上的异常本机代理、远控与非办公时段内网连接行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Attestation process security - Apple Support](https://support.apple.com/guide/security/attestation-process-security-sec97eb9e2f2/web)
