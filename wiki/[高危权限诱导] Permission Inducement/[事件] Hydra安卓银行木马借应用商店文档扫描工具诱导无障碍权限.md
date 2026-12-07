---
title: "[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/全球"
date: "2023-06"
tactics: ["Initial Access", "Privilege Escalation"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限

## 1. 事件摘要与核心载体
老牌安卓银行木马 Hydra 伪装为官方应用商店中的文档扫描工具（`Document Manager`），上架初期表现正常以通过审核，后续诱导用户下载扩展更新并索取无障碍服务权限，实施金融应用界面覆盖与账号盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 在应用商店上架实用文档工具应用吸引自然下载 → 2. 安装后弹窗提示需下载功能插件并引导授予无障碍与未知来源权限 → 3. 后台静默拉取 Hydra 银行木马核心载荷 → 4. 监控银行与加密钱包应用启动，弹出高仿覆盖层窃取凭证与验证码。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字弹窗话术（以功能升级/组件补全名义索取高危权限）。

## 4. 3B Agent 端侧防御与检测要点
对实用工具类应用索取无障碍服务或安装未知应用权限一律拒绝；端侧 Agent 监控应用动态加载未签名 DEX 并叠加窗口覆盖层的行为。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202401_Hydra_CommerzbankUpdate_TripleCrown_A11yAdminNotif_AbuAzizCert_3779e67d|Android 2024-01 Hydra 德国商业银行 Commerzbank Banking Update（无障碍 + 设备管理器 + 通知监听三冠王 + 录屏禁用锁屏 + 印尼自签证书实样）]]（`2024-01-11` | `Android` | `3779e67d696b`）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Hydra` / `com.bafraawva.tosljjouv` | `fb61404d33ac3fb9...` | 伪装 `Play Store` + 全满 6 项破坏性 `DeviceAdmin`（`wipe-data`/`reset-password`/`force-lock`）+ 按键过滤无障碍 `canRequestFilterKeyEvents` | [查看完整逆向](./samples/%5Bsample%5D%20Hydra_com.bafraawva.tosljjouv_fb61404d.md) |

## 5. 权威一手信源
- [Cyble: Hydra Android Malware Distributed via Play Store](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store/)
- [Hydra (`com.grand.snail` / `c0e391e2`) — Commerzbank银行全屏四步禁返回教学+关Play Protect与小米三星专页弹窗实测逆向](samples/[sample]%20Hydra_com.grand.snail_c0e391e2.md)
- [Hydra (`com.grand.thinpad` / `c565f4b9`) — 2024-03 Chrome DexProtector加密壳+北京开发者证书与禁用Play Protect四步教学实测逆向](samples/[sample]%20Hydra_com.grand.thinpad_c565f4b9.md)
