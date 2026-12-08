# [事件] Android Ionic Identity Vault生物识别认证绕过缺陷（Compass）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 Ionic Identity Vault 生物识别认证绕过致免指纹解锁敏感凭据（Compass）  
> **漏洞/事件标识**：`Compass Security — Ionic Identity Vault Biometric Bypass` ｜ **公开日期**：2021-09-08 ｜ **采集批次**：`Hop 238A`（`v9.6.0`）

## 1. 核心机制与权限边界绕过分析
Compass Security 披露 Android 跨平台金融/企业应用常用的 **Ionic Identity Vault** 生物识别认证绕过缺陷：由于其底层 Android KeyStore 密钥条目未强制绑定用户认证要求（`setUserAuthenticationRequired`），本地攻击者或注入脚本可绕过前台指纹/面容识别界面直接解密提取受保护会话凭据。

## 2. 界面诱骗与交互利用面（§0）
前台看似强制要求指纹或人脸解锁的安全保险箱界面，底层密钥却未真正受硬件生物识别密码学绑定保护。

## 3. 端侧行为序列
1. 目标金融或企业 Android 应用使用存在配置缺陷的 Identity Vault 保护本地会话令牌。
2. 本地攻击者或运行期 Hook 绕过前端生物识别弹窗校验逻辑。
3. 因底层 KeyStore 密钥未强制要求硬件生物识别解锁，直接读取并解密受保护凭据。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 破坏用户对生物识别锁屏/保险箱的安全预期，在无真实指纹确认下静默解锁敏感凭据。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 升级至修复版本并确保所有高敏 KeyStore 密钥严格启用 `CryptoObject` 强绑定的硬件生物识别认证要求。 |
| **HSDR（端侧检测响应）** | 监测高敏金融应用在未经过系统 `BiometricPrompt` 成功回调的情况下异常触发 KeyStore 解密与会话恢复。 |
| **page-tagger（界面识别）** | 对宣称支持强生物识别保护但运行于异常注入环境的应用给出安全降级提示。 |
| **3B Agent（端侧智能体）** | 发现运行期框架尝试绕过生物识别对话框直接提取应用加密库凭据时立即阻断。 |

## 6. 一手来源与溯源证据
- [Compass Security (2021-09-08) — Ionic Identity Vault Biometric Authentication Bypass](https://blog.compass-security.com/2021/09/ionic-identity-vault-biometric-authentication-bypass/)
