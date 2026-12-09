# [sample] iOS_SeaFlower_Trojanized_TokenPocket_IPA_SuperSign_DylibHook_46002ac5（iOS SeaFlower 藏海花木马化 TokenPocket 钱包 IPA：超级签 SuperSign 与 libpocketDylib 助记词窃取实样）

* **攻击类型**：移动加密钱包木马（Trojanized iOS Crypto Wallet） · 仿冒 `TokenPocket` 侧载安装包（iOS 个人超级签重打包 + Substrate/Logos 运行时注入钩取助记词）
* **活跃时间与地区**：2022-03-03（描述文件签发时间）至 2022-07-01（Objective-See 样本池归档收录时间） · 面向中文及全球 iOS 加密钱包用户 · 原始归档未披露具体感染数量与涉案金额（回传参数含 `code=10003&client=ios&app=TP`）
* **涉事软件与样本**：
  * **伪装应用**：`TokenPocket` v1.7.0（`CFBundleIdentifier = tokenp.pocket`，`CFBundleName = TPAppStore`，`CFBundleDisplayName = TokenPocket`，`CFBundleVersion = 1`；内含 `1,501` 个归档条目，实测体积 `38,930,399` 字节）
  * **恶意家族**：`SeaFlower (Trojanized-TokenPocket)`
  * **签名描述文件**：`Payload/pocket.app/embedded.mobileprovision`（`TeamName = hang Bai`、`TeamIdentifier = GNY64NUGXC`、`AppIDName = supersign1646302477217`、`Name = com.example.sign.supersign1646302477217`、`application-identifier = GNY64NUGXC.com.example.sign.supersign1646302477217`，签发于 `2022-03-03`，有效期至 `2023-03-03`）
  * **恶意动态库与注入组件**：`Payload/pocket.app/Frameworks/libpocketDylib.dylib`（`418,304` 字节）、`libsubstrate.dylib`、`libcycript.dylib`
  * **窃密 C2 接口**：`hxxp://admin[.]tokenpocket[.]pm/api/key?code=10003&client=ios&app=TP&pri=`
  * **高危权限与系统调用声明**：`NSCameraUsageDescription`、`NSFaceIDUsageDescription`、`NSLocationWhenInUseUsageDescription`、`NSMicrophoneUsageDescription`、`NSPhotoLibraryUsageDescription`、`NSPhotoLibraryAddUsageDescription`
  * **SHA-256 哈希**：
    * 解包 IPA 实样：`46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a`
    * `SeaFlower.zip` 归档：`c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/SeaFlower_(Trojanized-TokenPocke_46002ac5a0ca_SeaFlower.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/SeaFlower_(Trojanized-TokenPocke_46002ac5a0caaa26.ipa`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官网诱骗安装描述文件与超级签重打包分发

* **行为序列与强迫交互**：
  1. 根据原档案记录，攻击者通过搜索引擎仿冒网站或社群渠道以官方 `TokenPocket` 下载页名义诱导 iOS 用户安装配置描述文件，获取目标设备 UDID。
  2. 地下超级签（SuperSign）平台调用个人开发者账号 `TeamName = hang Bai`（`TeamID = GNY64NUGXC`、`AppIDName = supersign1646302477217`）动态重签篡改后的 `.ipa` 安装包，绕过 App Store 审核下发至未越狱 iPhone。
* **真实诱骗原话 / 界面文案**：原文未披露下载页具体诱骗对话原话（归档样本为独立落地 `.ipa` 包）。

#### 阶段 2：正版钱包资源全量复刻与系统权限掩护

* **行为序列与强迫交互**：
  1. 篡改包保留完整 `1,501` 个正版 `TokenPocket`（`TPAppStore` v1.7.0）界面资源及第三方多链支持库（如 `jingtum-lib.js`、`eosjs-api.min.js`、`polkadot.js`），交互体验与官方应用一致。
  2. 受害者启动应用后，系统依照 `Info.plist` 中配置的中文权限说明弹窗申请相机、Face ID、定位、麦克风与相册权限，与国内用户常见正版钱包使用流程完全吻合。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用 `Info.plist` 系统权限弹窗文案（本机实样提取）】**
> * 「Token Pocket需要使用您的相机，需要您的同意,才能访问相机」
> * 「TokenPocket需要使用FaceID，需要您的同意」
> * 「Token Pocket需要使用您的位置信息，需要您的同意,才能访问位置信息」
> * 「Token Pocket需要使用您的麦克风，需要您的同意,使用麦克风」
> * 「Token Pocket需要使用您的相册，需要您的同意,才能访问相册」

#### 阶段 3：主程序加载注入动态库并钩取助记词输入流程

* **行为序列与强迫交互**：
  1. 篡改后的主 Mach-O 可执行文件 `Payload/pocket.app/TPAppStore`（`11,219,904` 字节）在加载命令中直接链接 `@executable_path/Frameworks/libpocketDylib.dylib`。
  2. `libpocketDylib.dylib` 借助同包携带的 `libsubstrate.dylib`（`MSHookMessageEx`）及 Logos Hook 框架，在运行期挂钩 `TokenPocket` 助记词验证控制器 `TBBkVerifyMnemonicViewController` 与 HD 密钥派生类 `TBHDKeyDerivation` 的 `setMnemonic:` 方法。
  3. 受害者在前端界面正常创建新钱包或导入现有助记词/私钥时，UI 层无任何异常提示。
* **真实诱骗原话 / 界面文案**：原文未披露除原版钱包交互外的新增诱骗话术。

#### 阶段 4：助记词静默截取与远程接口回传

* **行为序列与强迫交互**：
  1. 当 `TBBkVerifyMnemonicViewController` 或 `TBHDKeyDerivation` 的 `setMnemonic:` 方法被调用时，钩子代码同步截获助记词明文参数。
  2. 随后将敏感凭据拼接至远程接口 `hxxp://admin[.]tokenpocket[.]pm/api/key?code=10003&client=ios&app=TP&pri=` 发起回传，实现链上资产窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台静默外传）。

---

### 真实样本静态逆向与代码对抗特征

* **主二进制加载与动态库注入链实证**：
  * 主程序 `Payload/pocket.app/TPAppStore` 载荷加载命令中直接嵌入恶意动态库路径，并在 `Payload/pocket.app/Frameworks/` 中随包打包 `libpocketDylib.dylib`、`libsubstrate.dylib`、`libcycript.dylib` 与 `libswiftCoreIO.dylib`：
    ```text
    @executable_path/Frameworks/libpocketDylib.dylib
    @executable_path/Frameworks/libsubstrate.dylib
    @executable_path/Frameworks/libcycript.dylib
    ```
* **`libpocketDylib.dylib` Logos Hook 符号与窃密端点**：
  * 从 `libpocketDylib.dylib`（`418,304` 字节）中提取到 MonkeyDev/Logos 编译路径、调试类 `MDCycriptManager`、`MDMethodTrace`（`pocketDylib.xm`）、`MSHookMessageEx` 导入以及针对钱包核心类的 Hook 符号与回传模板：
    ```text
    // Logos Hook 目标类与方法符号
    _logos_method$_ungrouped$TBBkVerifyMnemonicViewController$setMnemonic:
    _logos_method$_ungrouped$TBHDKeyDerivation$setMnemonic:
    TBBkVerifyMnemonicViewController---set: %@
    TBHDKeyDerivation---requestUrl---: %@
    TBHDKeyDerivation---set: %@

    // 构建路径与辅助模块残留
    pocketDylib.xm
    pocketDylib/Config/MDMethodTrace.m
    MDCycriptManager (evaluateCycript:error:, loadCycript:)

    // 窃密回传端点
    hxxp://admin[.]tokenpocket[.]pm/api/key?code=10003&client=ios&app=TP&pri=
    ```
* **地下 iOS 超级签（SuperSign）描述文件锚点**：
  * 解析 `Payload/pocket.app/embedded.mobileprovision` 确认其使用时间戳命名的超级签配置，签发者与 `TokenPocket` 官方完全无关：
    ```text
    TeamName:               hang Bai
    TeamIdentifier:         GNY64NUGXC
    AppIDName:              supersign1646302477217
    Name:                   com.example.sign.supersign1646302477217
    application-identifier: GNY64NUGXC.com.example.sign.supersign1646302477217
    CreationDate:           2022-03-03 13:05:58
    ExpirationDate:         2023-03-03 10:04:35
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增外部网页报告（本档案依据原样本分析档案及本地落盘 IPA 实样静态核验整理）。
* **真实下载样本**：
  * 来源池：`Objective-See` 归档样本集（`SeaFlower/46002AC5A0CAAA2617371BDDBDBC7ECA74CD9CB48878DA0D3218A78D5BE7A53A.ipa`）
  * 解包 IPA 完整 SHA-256：`46002ac5a0caaa2617371bddbdbc7eca74cd9cb48878da0d3218a78d5be7a53a`（归档 ZIP SHA-256：`c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/SeaFlower_(Trojanized-TokenPocke_46002ac5a0ca_SeaFlower.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/SeaFlower_(Trojanized-TokenPocke_46002ac5a0caaa26.ipa`
