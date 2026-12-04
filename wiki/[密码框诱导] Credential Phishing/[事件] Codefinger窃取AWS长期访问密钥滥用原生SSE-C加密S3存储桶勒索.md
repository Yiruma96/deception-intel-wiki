---
title: "[事件] Codefinger窃取AWS长期访问密钥滥用原生SSE-C加密S3存储桶勒索"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/云基础设施"
date: "2025-01"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] Codefinger窃取AWS长期访问密钥滥用原生SSE-C加密S3存储桶勒索

## 1. 事件摘要与核心载体
Halcyon 与 AWS Security Blog 2025 年 1 月披露，勒索团伙 Codefinger 利用泄露或被盗的长期 AWS IAM 访问密钥，无需投放任何传统恶意软件，直接调用 Amazon S3 原生客户自提供密钥加密（SSE-C）原地覆写加密云存储对象，并设置 7 天自动删除生命周期策略逼迫受害企业支付赎金。

## 2. 端侧交互行为链（4 阶段）
1. 通过公开代码库扫描或窃密木马获取具 S3 读写权限的长期 AWS IAM 访问密钥 → 2. 自动化校验密钥权限并枚举目标账户内核心 S3 存储桶 → 3. 调用原生加密复制接口结合攻击者自生成 AES-256 密钥原地加密对象（云日志不留明文密钥） → 4. 配置 7 天自动销毁策略并投递勒索信索要解密密钥赎金。

## 3. 权威披露原话与诱骗信号
> While the above technique makes use of SSE-C encryption, the root cause of this and a large portion of security events is the compromise of long-term access keys.

## 4. 3B Agent 端侧防御与检测要点
彻底淘汰静态长期 IAM 密钥改用临时角色凭证，在存储桶策略中显式拒绝非必要 SSE-C 加密请求，并启用对象锁定（Object Lock）与跨账户不可变备份。

## 5. 权威一手信源
- [AWS Security Blog: Preventing Unintended Encryption of Amazon S3 Objects](https://aws.amazon.com/blogs/security/preventing-unintended-encryption-of-amazon-s3-objects/)
- [Halcyon: Codefinger Ransomware Encrypting S3 Buckets with SSE-C](https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c)
