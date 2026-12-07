# [事件] Apple官方CertificatePreference描述文件载荷规范：强制绑定指定域名客户端身份证书，防范伪造身份配置劫持

- **追踪批次**：`Hop-153B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档CertificatePreference规范通过配置描述文件将特定证书身份与目标主机名/域名自动匹配绑定，揭示恶意描述文件篡改客户端身份证书偏好以劫持双向TLS（mTLS）或邮件加密身份的风险面。

## 1. 机制与诱骗面综述

Apple Developer官方《CertificatePreference》定义了在macOS与iOS中将特定客户端数字身份证书与指定URL/主机名或邮件地址自动关联的描述文件载荷。正常企业环境借此省去员工访问内网mTLS门户时反复弹窗选择客户端证书的麻烦；但在针对企业Mac的定向配置投毒场景下，恶意.mobileconfig若捆绑伪造客户端证书与CertificatePreference偏好载荷，即可悄然改变系统访问特定企业域名时的默认身份匹配逻辑或误导加密通信信任链，须与CertificateRoot/SCEP一同纳入描述文件证书类载荷静态白名单审计。

## 2. 端侧四阶段交互链

1. 企业Mac用户通过双向TLS（mTLS）客户端证书访问内部研发与财务系统 → 2. 定向攻击者分发伪装为“企业证书修复包”的恶意.mobileconfig，内嵌CertificatePreference载荷改写特定企业域名的默认身份证书映射 → 3. 受害者批准安装后，系统在访问目标企业服务时自动选用异常身份证书或配合同文件代理载荷触发异常认证提示 → 4. 端侧SG应对未知来源描述文件中全部证书类载荷（含CertificatePreference/PKCS1/Root）实施集中审计与阻断

## 3. 核心要点提炼

> Apple CertificatePreference载荷可自动将特定身份证书绑定至目标主机名，未知来源手动安装该类证书配置应纳入企业防篡改审计。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应将非企业白名单签名的CertificatePreference载荷与CertificateRoot、SCEP同等纳入证书类高敏配置拦截范围。

## 5. 一手验证来源

- [CertificatePreference | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/certificatepreference)
