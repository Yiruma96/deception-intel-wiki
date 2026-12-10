# [事件] Fakecalls Android 合法签名滥用与远程呼叫转移删通话记录劫持链

* **攻击类型**：高危权限诱导 · 合法签名证书滥用 + `assets/introduction.html` 伪装释毒器（Dropper）+ 远程呼叫转移与短信/通话记录擦除（Android 银行木马）
* **活跃时间与地区**：2022 年 8 月首次发现样本，2023 年 4 月 20 日 McAfee Labs 披露（攻击者于披露前数日仍在更新钓鱼域名） · 韩国
* **涉事软件与样本**：
  * **恶意家族**：**Fakecalls**（McAfee 检出名：`Android/Banker`）
  * **冒充应用名**：Dropper 伪装名 `신한신청서`（新韩申请书）；Banker 主载荷伪装名 `보안인증서`（安全认证书），复用真实韩国银行应用图标
  * **签名滥用特征**：滥用韩国某知名大型 IT 服务企业（业务涵盖 IT、游戏、支付与广告）曾用于 Google Play 正版应用的合法签名密钥（该企业事后已更换全部正版应用的签名密钥）
  * **钓鱼与 C2 域名**：`http://o20-app.dark-app.net`、`http://o20.orange-app.today`、`http://orange20.orange-app.today`
  * **13 个披露样本 SHA-256**：
    * Dropper（`신한신청서`）：`7f4670ae852ec26f890129a4a3d3e95c079f2f289e16f1aa089c86ea7077b3d8`、`9e7c9b04afe839d1b7d7959ad0092524fd4c6b67d1b6e5c2cb07bb67b8465eda`、`21ec124012faad074ee1881236c6cde7691e3932276af9d59259df707c68f9dc`、`9621d951c8115e1cc4cf7bd1838b8e659c7dea5d338a80e29ca52a8a58812579`
    * Banker（`보안인증서`）：`60f5deb79791d2e8c2799e9af52adca5df66d1304310d1f185cec9163deb37a2`、`756cffef2dc660a241ed0f52c07134b7ea7419402a89d700dffee4cc6e9d5bb6`、`6634fdaa22db46a6f231c827106485b8572d066498fc0c39bf8e9beb22c028f6`、`52021a13e2cd7bead4f338c8342cc933010478a18dfa4275bf999d2bc777dc6b`、`125772aac026d7783b50a2a7e17e65b9256db5c8585324d34b2e066b13fc9e12`、`a320c0815e09138541e9a03c030f30214c4ebaa9106b25d3a20177b5c0ef38b3`、`c7f32890d6d8c3402601743655f4ac2f7390351046f6d454387c874f5c6fe31f`、`dbc7a29f6e1e91780916be66c5bdaa609371b026d2a8f9a640563b4a47ceaf92`、`e6c74ef62c0e267d1990d8b4d0a620a7d090bfb38545cc966b5ef5fc8731bc24`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒韩国银行钓鱼网站投放与合法签名伪装

* **行为序列与强迫交互**：
  1. 攻击者搭建仿冒韩国银行官方网站的钓鱼页面（未在 Google Play 或官方应用商店上架），诱导用户下载图标与真实银行应用一致、名为 `신한신청서` 的 Dropper 安装包。
  2. 该恶意样本使用了韩国某大型知名 IT 服务企业曾经使用的合法签名密钥（Keystore）进行签名，利用 Android 系统「同签名即同开发者」的信任机制绕过基于签名的静态安全检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体文字话术。

#### 阶段 2：首启即诱导授权「安装其他应用」释放伪装 HTML 的主载荷

* **行为序列与强迫交互**：
  1. 受害者首次启动第一阶段 Dropper 应用后，应用立即弹出系统安装引导，请求授予「安装其他应用（未知来源应用安装）」权限。
  2. Dropper 内部通过解密后的 DEX 代码读取 `assets/introduction.html` 文件的 Android 包信息，实质上该文件并非浏览器 HTML 文档，而是伪装为 `.html` 后缀的完整第二阶段 APK（名为 `보안인증서` 的 Banker 主载荷）。
  3. 受害者点击授权后，系统拉起安装界面尝试安装由 `introduction.html` 释放出的主恶意应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 用户启动应用后，Dropper 立即请求安装另一个应用的权限，并引导安装隐藏于 `assets/introduction.html` 中的主恶意载荷。

#### 阶段 3：主载荷索要敏感权限并借助合法 Push SDK 建连 C2

* **行为序列与强迫交互**：
  1. 在即将安装第二阶段释放出的主恶意载荷（`보안인증서`）时，界面向用户索要多项访问个人敏感信息的高危权限。
  2. 安装完成后，主载荷注册多个后台服务（Services）与广播接收器（Receivers），用于接管设备通知并建立远程控制链路；不同于常规自建长连接木马，该样本利用**合法第三方推送 SDK（legitimate push SDK）**接收来自远程 C2 服务器的控制指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远程呼叫转移、定向拦截短信与通话/短信消痕收割

* **行为序列与强迫交互**：
  1. 攻击者通过 C2 管理后台下发多达 28 类远程指令，全方位劫持受害者的通信与设备数据：
     * **呼叫转移与通话劫持**：通过 `zhuanyi`（带参设置呼叫转移）与 `assign_zhuanyi`（设置呼叫转移）篡改呼转目标，并可通过 `record_telephone` 开启通话录音、`incoming_transfer` 上传来电号码；
     * **短信全量/定向拦截**：通过 `lanjie` 屏蔽来自指定号码的短信、`note_intercept` 拦截指定号码短信、`intercept_all_phone` 拦截全部短信，并借 `note` / `per_note` 上传短信内容；
     * **通讯录、通话记录与全盘文件窃密**：上传通讯录（`num_address_list`）、通话记录（`all_address_list`）、已安装应用名（`soft_name`）、指定文件或遍历上传全部可访问文件（`file` / `allfiles`）；
     * **双向擦除销毁证据**：通过 `del_phone_record` / `clear_phone_record` 删除单条或全部通话记录、通过 `clear_note` 删除短信、通过 `deleteFile` / `clear_date` 删除文件以及 `deleteContact` / `clear_phone_contact` 删除联系人，使受害者无法察觉银行或机构外呼与验证码异动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加密加壳与双重文件伪装**：
  * Dropper 采用了 **腾讯乐固加壳（Tencent's Legu Packer）** 的原生库文件对恶意代码进行加密保护以逃避静态分析与检测；
  * 解密 DEX 后可见异常逻辑：代码读取 `assets/introduction.html` 的 Android Package 信息，利用扩展名欺骗将第二阶段 APK 隐藏在普通网页资源文件名下。
* **合法签名证书滥用**：样本签发证书与韩国主流 IT 企业原合法应用完全一致，借此绕过基于开发商签名白名单或证书信誉的静态校验。
* **合法推送 SDK 隐蔽指令通道与完整 C2 指令表**：
  * 主载荷除注册通知控制相关的 Services 与 Receivers 外，借助合法 Push SDK 下发以下 28 条 C2 控制指令：

| 指令名 | 功能描述 | 指令名 | 功能描述 |
| :--- | :--- | :--- | :--- |
| `note` | 上传短信 | `no_listener_num` | 停止监控特定号码 |
| `incoming_transfer` | 上传来电号码 | `rebuild` | 重置并与 C2 重连 |
| `del_phone_record` | 删除通话记录 | `deleteFile` | 删除文件 |
| `zhuanyi` | 带参设置呼叫转移 | `num_address_list` | 上传通讯录 |
| `clear_note` | 删除短信 | `addContact` | 添加联系人 |
| `assign_zhuanyi` | 设置呼叫转移 | `all_address_list` | 上传通话记录 |
| `file` | 上传文件 | `deleteContact` | 删除联系人 |
| `lanjie` | 屏蔽指定号码短信 | `note_intercept` | 拦截指定号码短信 |
| `allfiles` | 查找并上传全部可访问文件 | `intercept_all_phone` | 拦截全部短信 |
| `email_send` | 发送电子邮件 | `clear_date` | 删除全部文件 |
| `record_telephone` | 开启通话录音 | `clear_phone_contact` | 删除全部联系人 |
| `inout` | 在 C2 服务器重新映射 | `clear_phone_record` | 删除全部通话记录 |
| `blacklist` | 注册黑名单 | `per_note` | 快速上传短信 |
| `listener_num` | 无实际功能 | `soft_name` | 上传已安装应用名称 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [McAfee Labs — Fakecalls Android Malware Abuses Legitimate Signing Key](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/fakecalls-android-malware-abusing-legitimate-signing-key)
