# [事件] Codefinger窃取AWS长期访问密钥滥用原生SSE-C加密S3存储桶勒索

* **攻击类型**：云端长期 IAM 凭据泄露利用 × 原生云服务滥用（Abusing AWS Native Services）× Amazon S3 客户自提供密钥服务端加密（SSE-C）原地覆写勒索 × S3 对象生命周期 7 天销毁施压
* **活跃时间与地区**：2025 年 1 月由 Halcyon RISE 团队与 AWS Security Blog 披露（AWS 于 2025 年 1 月 17 日及 3 月 18 日连续更新安全通告） · 波及全球 Amazon S3 云存储基础设施租户 · Halcyon 披露近几周内已确认 **2 起**受影响企业案例（均非 Halcyon 在保客户），AWS 主动防御工具拦截了高比例的同类未遂请求
* **涉事软件与样本**：
  * 威胁行为者：`Codefinger`（不投放任何传统二进制勒索软件，纯依托有效但未经授权的长期凭证调用原生云 API 实施加密）
  * 核心滥用权限与接口：长期 AWS IAM 访问密钥（Access Key / Secret Key）的 `s3:GetObject` 与 `s3:PutObject` 权限；S3 `CopyObject` / `PutObject` 结合客户自提供密钥加密（SSE-C）请求头 `x-amz-server-side-encryption-customer-algorithm`；S3 Object Lifecycle Management API（设置 7 天删除生命周期策略）
  * 审计与日志特征：AWS CloudTrail 数据事件记录 `requestParameters.x-amz-server-side-encryption-customer-algorithm` 及加密密钥的 HMAC 值，云端不落盘明文 AES-256 密钥

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜寻并获取泄露或被盗的长期 AWS IAM 访问密钥

* **行为序列与强迫交互**：
  1. 整个攻击链不利用 AWS 云平台自身漏洞，而是以合法但泄露的云账户凭据为突破口。
  2. Codefinger 通过扫描公开代码库或利用其他渠道获取的泄露/被盗长期 AWS IAM 访问密钥（Access Key / Secret Key），定位可访问目标云环境的凭证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：自动化验证 S3 读写权限并定位目标存储桶

* **行为序列与强迫交互**：
  1. 攻击者筛选并验证所获长期访问密钥是否具备对 Amazon S3 对象执行 `s3:GetObject` 与 `s3:PutObject` 请求的权限。
  2. 权限确认后，枚举目标 AWS 账户下的核心 S3 存储桶与待加密对象清单，准备原地覆写加密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用原生 SSE-C 原地覆写加密并设置 7 天自动销毁倒计时

* **行为序列与强迫交互**：
  1. 攻击者在本地生成对称 AES-256 加密密钥并自行保存，随后调用 S3 `CopyObject` / `PutObject` 操作并传入 `x-amz-server-side-encryption-customer-algorithm` 请求头，利用 AWS 原生“客户自提供密钥服务端加密（SSE-C，2014 年起上线）”机制原地覆写加密存储桶中的业务数据对象。
  2. AWS 仅在服务端内存处理该密钥完成加密，绝不持久化存储明文密钥；AWS CloudTrail 仅记录该密钥的 HMAC（基于哈希的消息认证码），既无法用于取证分析，也无法逆向重构出解密密钥，使得受害者在不掌握攻击者本地密钥的情况下永久失去数据恢复能力（除非事前开启 S3 版本控制或异地不可变备份）。
  3. 紧接着，Codefinger 调用 S3 Object Lifecycle Management API，为受加密影响的文件配置 **7 天后自动删除**的生命周期策略，人为制造极强的数据永久销毁紧迫感。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：在受影响目录投放勒索信并威胁禁止修改账户权限

* **行为序列与强迫交互**：
  1. 完成数据覆写与生命周期销毁规则设置后，Codefinger 在每个受影响的 S3 目录中写入勒索信文本文件。
  2. 受害企业运维或安全人员在云存储目录中发现勒索信后，被迫在 7 天销毁倒计时内决定是否向信中指定的比特币地址支付赎金以换取本地 AES-256 解密密钥。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（S3 受影响目录内勒索信内容）】**
> * 勒索信内提供攻击者的比特币（Bitcoin）收款钱包地址以及对应此次加密数据的客户端编号（client ID），并以文件将在 7 天内自动删除作为最后期限，明确警告受害者不得更改 AWS 账户权限或变动加密文件，否则将立即终止赎金谈判。

---

### 真实样本静态逆向与代码对抗特征

* **CloudTrail 取证与不可逆加密机制特征**：
  * 攻击触发的 S3 数据事件在 AWS CloudTrail 中仅表现为合法 API 调用，且关键字段为 `requestParameters.x-amz-server-side-encryption-customer-algorithm` 与密钥 HMAC，无明文密钥落盘。
* **AWS 官方 S3 桶策略与组织资源控制策略（RCP）阻断条件特征**：
  * 通过检测 `s3:x-amz-server-side-encryption-customer-algorithm` 条件键是否非空（`Null == "false"`），可识别并拒绝未经授权的 SSE-C 对象上传与覆写：
    ```json
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Sid": "RestrictSSECObjectUploads",
          "Effect": "Deny",
          "Principal": "*",
          "Action": "s3:PutObject",
          "Resource": "arn:aws:s3:::<your-bucket-name>/*",
          "Condition": {
            "Null": {
              "s3:x-amz-server-side-encryption-customer-algorithm": "false"
            }
          }
        }
      ]
    }
    ```
  * 组织级 RCP 策略（覆盖全部存储桶资源 `*`）：
    ```json
    {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Sid": "RestrictSSECObjectUploads",
          "Effect": "Deny",
          "Principal": "*",
          "Action": "s3:PutObject",
          "Resource": "*",
          "Condition": {
            "Null": {
              "s3:x-amz-server-side-encryption-customer-algorithm": "false"
            }
          }
        }
      ]
    }
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AWS Security Blog: Preventing Unintended Encryption of Amazon S3 Objects](https://aws.amazon.com/blogs/security/preventing-unintended-encryption-of-amazon-s3-objects)
  * [Halcyon: Codefinger Ransomware Encrypting S3 Buckets with SSE-C](https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c)
