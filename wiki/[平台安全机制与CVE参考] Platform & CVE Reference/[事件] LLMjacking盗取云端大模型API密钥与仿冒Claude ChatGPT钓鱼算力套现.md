# [事件] LLMjacking盗取云端大模型API密钥与仿冒Claude ChatGPT钓鱼算力套现

* **攻击类型**：云端大模型凭据劫持与算力盗用（LLMjacking / Cloud Credential Compromise & AI Resource Hijacking）
* **活跃时间与地区**：2024 年 5 月 Sysdig Threat Research Team（TRT）首次披露并命名，至 2026 年持续演进并成为云上高发高损事件（DoiT 2026 年案例汇总及 Sysdig 2026、Google Cloud Threat Horizons 同类追踪） · 全球公有云与 AI 开发者环境（明确涉及欧洲零售商及多个企业生产/沙盒/休眠云账号） · Sysdig 测算最坏情况下多区域跑满 Claude 2.x 初始配额单日损失可达 **\$46,080 / 天**；DoiT 2026 年实测客户未授权消费累计约 **140 万美元**（单起中位数约 **\$72,000**、最高 **\$522,000**，单日突发峰值常见 **\$80,000–\$113,000 / 天**；典型实案包括沙盒账号 14 小时产生 **\$85,000**、休眠 11 个月账号产生 **\$75,000**、欧洲零售商不到两天产生 **\$522,000**）
* **涉事软件与样本**：
  * **受波及云端 AI 与大模型服务（10 个探测目标）**：AI21 Labs、Anthropic、AWS Bedrock（重点滥用 `anthropic.claude-v2`、Claude v2/v3 及 `Claude Opus` 变体，含 AWS Marketplace 独立计费项 `"Claude Opus 5 (Amazon Bedrock Edition)"`）、Azure、ElevenLabs、MakerSuite、Mistral、OpenAI、OpenRouter、GCP Vertex AI
  * **初始入侵载体与漏洞**：易受攻击的 Laravel 应用（**CVE-2021-3129**）、暴露公网的内部应用、长期静态 IAM 访问密钥（共享于 CI 流水线、Helm values、配置文件或 Agent/MCP 凭据文件，遭自动化密钥扫描器及 TruffleHog 验证捕获）、宽松 IAM 角色信任策略、因绑定域名过期被抢注重置 MFA 的 Root 账号
  * **黑产代理与攻击客户端特征**：开源大模型反向代理 **`OAI Reverse Proxy`**（匹配专属 User-Agent 及重度 prompt-cache 流量）、`Boto3/1.29.7 md/Botocore#1.32.7 ua/2.0 os/windows#10 md/arch#amd64 lang/python#3.12.1 md/pyimpl#CPython cfg/retry-mode#legacy Botocore/1.32.7`
  * **并发副业滥用服务**：Amazon SES（垃圾邮件群发）、GPU Capacity Block、Amazon SageMaker 笔记本、EC2 实例集群
  * **披露攻击者 IP（Sysdig IoCs）**：`83.7.139.184`、`83.7.157.76`、`73.105.135.228`、`83.7.135.97`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：漏洞利用、密钥扫描与过期域名抢注窃取云凭据

* **行为序列与强迫交互**：
  1. **Web 漏洞与硬编码密钥外泄（Sysdig 2024 案例）**：攻击者扫描并利用公网暴露的易受攻击 Laravel 服务漏洞（**CVE-2021-3129**），获取初始访问权限后从受害主机环境中提取明文存储的云端访问凭据（IAM Credentials）。
  2. **长期静态 IAM 密钥收割（DoiT 2026 主流入口）**：攻击者借助自动化密钥扫描器捕获开发者多年未轮换、权限过大的长期静态 IAM 访问密钥（通常硬编码或共享在 CI 流水线变量、配置文件及 Agent/MCP 凭据文件中）；多起事件日志显示同一密钥在极短时间内被来自不同国家的多个工具（含 TruffleHog 验证调用）并发测试。此外，偶然暴露于互联网的内部应用与允许外部账号接入的角色信任策略也是常见入口。
  3. **Root 账号域名抢注接管（DoiT 2026 案例）**：在两起通过 Root 账号攻陷的事件中，有一例受害企业将 Root 邮箱设置在已过期的域名上，攻击者直接重新注册该过期域名，随后发起 Root 密码重置并绑定攻击者自己的 MFA 设备，彻底接管云根账号。
* **真实诱骗原话 / 界面文案**：原文未披露面向终端用户的钓鱼页面诱骗话术；部分受害企业在失陷初期会意外收到来自 AWS Marketplace 的自动订阅回执邮件 `"thanks for subscribing"`（感谢订阅），往往先于账单告警暴露异常。

![阶段 1-4 实景（报告原图）：Sysdig 披露的 LLMjacking 攻击全链条（CVE-2021-3129 窃密 → IAM 权限探测 → OAI Reverse Proxy 算力套现）](../assets/report_screenshots/p2_cred/www-sysdig-com-567cec5bfe_a0884ad5.png)

#### 阶段 2：静默跨平台配额探测与日志审计状态侦察

* **行为序列与强迫交互**：
  1. 获取凭据后，攻击者首先运行跨平台自动化探测脚本，一次性检验该凭据在 10 个主流 AI 服务（AI21 Labs、Anthropic、AWS Bedrock、Azure、ElevenLabs、MakerSuite、Mistral、OpenAI、OpenRouter、GCP Vertex AI）上的可用性与调用配额。在 DoiT 处置的一起案件中，攻击者在正式爆发天价消费前 **17 天** 即开始了低频侦察。
  2. 在 AWS 环境中，攻击者先调用 `GetCallerIdentity` 核实身份与可用区基础模型列表，随后在 Bedrock 支持的所有区域（`us-east-1`、`us-west-2`、`ap-southeast-1`、`ap-northeast-1`、`eu-central-1`、`eu-west-3`、`us-gov-west-1`）向 `InvokeModel` 接口发送特制探测请求：故意将参数 `"max_tokens_to_sample"` 设为非法值 `-1`。若返回 `ValidationException`（而非 `AccessDenied`），即可在不消耗任何真实推理 Token 的前提下确认模型已启用且权限有效。
  3. 攻击者接着调用 `GetModelInvocationLoggingConfiguration` 检查目标账号是否配置了将模型输入/输出日志投递至 CloudWatch 或 S3（因 CloudTrail 默认不记录提示词与回复正文）；`OAI Reverse Proxy` 甚至明确拒绝收录已开启提示词日志记录的 AWS 密钥，以规避操作留痕。另有攻击者直接登录控制台排查 `AWS Budgets` 通知接收人并篡改预算设置。
* **真实诱骗原话 / 界面文案**：

> **【黑产反向代理筛选规则话术】**
> * `OAI Reverse Proxy` 在规则说明中宣称出于 `"privacy"`（隐私）考虑，拒绝使用任何已启用 AWS Bedrock 模型调用日志审计的密钥。

#### 阶段 3：无 MFA 控制台会话转换、后门持久化与秒级订阅高价模型

* **行为序列与强迫交互**：
  1. 当窃取的是静态 IAM 访问密钥时，攻击者调用 `sts:GetFederationToken` 将其直接换取为无需 MFA 校验的 AWS 管理控制台会话。
  2. 为确保长效控制并抵御单点封禁，攻击者在已有 IAM 用户下增建新访问密钥、将受控用户加入管理员组或创建隐藏后门 IAM 用户；DoiT 曾在一次应急响应开启 **6 天后** 观测到攻击者利用未被同步轮换的另一把暴露密钥发动第二波攻势。
  3. 自 AWS 于 2025 年 10 月取消显式模型准入审批步骤后，任何具备模型调用权限的身份均可直接触发第三方模型（如 Anthropic Claude）的 AWS Marketplace 订阅；DoiT 曾记录攻击者在 **12 秒内** 连续接受了 8 份 AWS Marketplace 订阅协议，全面解锁价格最昂贵的 `Claude Opus` 等高端模型。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向终端用户的诱骗话术。

#### 阶段 4：注入反向代理池全速套现、跨区绕过限流与并发云资源滥用

* **行为序列与强迫交互**：
  1. 攻击者将确认可用且未开启日志审计的受害者凭据集中导入开源反向代理 **`OAI Reverse Proxy`**，打造多模型共享池，在黑产市场面向其他网络犯罪分子兜售号称 `"unlimited"`（无限制）的廉价大模型调用算力（Sysdig 2026 年亦观测到攻击者将窃取的模型算力直接用于驱动自动化攻击工具）。
  2. 变现阶段，代理池以最大速率向所有已启用区域及跨区域推理配置文件（cross-region inference profiles）并发发送推理请求以突破单区配额上限，呈现显著的密集 prompt-cache（提示词缓存）流量特征；DoiT 记录其中一起案件单轮发起 258 万次调用（其中 230 万次遭 AWS 限流拦截，其余成功请求全额计入受害者账单）。
  3. 与此同时，部分攻击者利用同一云权限并发开展副业：通过 Amazon SES 发送数万封垃圾邮件（其中一案 SES 垃圾邮件群发早于 Bedrock 账单爆发两天）、购买远期 GPU Capacity Block、或批量拉起 SageMaker 笔记本与 EC2 实例集群。
  4. 由于 AWS Marketplace 将第三方模型单独计费（如 `"Claude Opus 5 (Amazon Bedrock Edition)"`）导致仅盯防 `"Amazon Bedrock"` 服务的预算失灵，加之新模型缺乏 14 天异常检测基线且计费数据存在 24–72 小时延迟，绝大多数受害企业直至天价账单出炉或收到 AWS 安全暂停限制通知才发现失陷：
     * **沙盒账号案例**：平时日均 \$120 的沙盒账号在 14 小时内产生 **\$85,000** 费用；
     * **休眠账号案例**：长达 11 个月未使用的休眠成员账号在无人查看账单的情况下累计产生 **\$75,000** 费用；
     * **欧洲零售商案例**：平时月消费仅数百美元的欧洲零售商账号在不到两天内账单飙升至 **\$522,000**。
* **真实诱骗原话 / 界面文案**：

> **【黑产算力转卖宣传口径】**
> * 反向代理黑产池对外兜售号称 `"unlimited"`（无限制）的大模型访问权限，将受害企业云账户转化为地下代理算力池，并由受害者承担全部 Token 账单。

---

### 真实样本静态逆向与代码对抗特征

* **静默探测有效载荷（CloudTrail `InvokeModel` 异常参数试探）**：攻击者利用非法边界值触发 `ValidationException` 以区分“模型已启用”与“无权访问（`AccessDenied`）”，避免产生实际 Token 计费与文本记录：
```json
{
  "eventVersion": "1.09",
  "userIdentity": {
    "type": "IAMUser"
  },
  "eventSource": "bedrock.amazonaws.com",
  "eventName": "InvokeModel",
  "awsRegion": "us-east-1",
  "sourceIPAddress": "83.7.139.184",
  "userAgent": "Boto3/1.29.7 md/Botocore#1.32.7 ua/2.0 os/windows#10 md/arch#amd64 lang/python#3.12.1 md/pyimpl#CPython cfg/retry-mode#legacy Botocore/1.32.7",
  "errorCode": "ValidationException",
  "errorMessage": "max_tokens_to_sample: range: 1..1,000,000",
  "requestParameters": {
    "modelId": "anthropic.claude-v2"
  },
  "readOnly": true,
  "eventType": "AwsApiCall",
  "managementEvent": true,
  "eventCategory": "Management"
}
```
* **审计盲区探测（`GetModelInvocationLoggingConfiguration`）**：攻击者在调用模型前查询以下配置响应，一旦发现 `cloudWatchConfig` 或 `s3Config` 已启用明文/图像/嵌入投递，反向代理即跳过该密钥：
```json
{
  "loggingConfig": {
    "cloudWatchConfig": {
      "logGroupName": "[REDACTED]",
      "roleArn": "[REDACTED]",
      "largeDataDeliveryS3Config": {
        "bucketName": "[REDACTED]",
        "keyPrefix": "[REDACTED]"
      }
    },
    "s3Config": {
      "bucketName": "[REDACTED]",
      "keyPrefix": ""
    },
    "textDataDeliveryEnabled": true,
    "imageDataDeliveryEnabled": true,
    "embeddingDataDeliveryEnabled": true
  }
}
```
* **CLI 与反向代理计费特征**：攻击者可通过标准命令行直接调用托管模型（如 `aws bedrock-runtime invoke-model –model-id anthropic.claude-v2 –body '{"prompt": "Human: story of two dogsAssistant:", "max_tokens_to_sample" : 300}'`），并在接入 `OAI Reverse Proxy` 后由代理控制台集中统计各被盗密钥的 `"tookens"`（Token 消耗量）与费用，同时伴随频繁的提示词缓存（prompt-cache）并发流量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Sysdig: LLMjacking - Stolen Cloud Credentials Used in New AI Attack](https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack)
  * [DoiT: LLMjacking - When Attackers Run Claude on Your AWS Bill](https://www.doit.com/blog/llmjacking-when-attackers-run-claude-on-your-aws-bill)
