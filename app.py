import streamlit as st
import random

# 设置页面配置，让标题栏看起来更正式
st.set_page_config(
    page_title="🌟 综合压抑指数评测",
    page_icon="🔮",
    layout="centered"
)

# --- 页面标题 ---
st.title("🌟 综合压抑指数评测 (Pro Max 网页版)")
st.write("---") # 添加一条分割线

# --- 输入表单区域 ---
# 使用 st.form 可以让用户填完所有信息后，点击一次按钮再计算，体验更好
with st.form("test_form"):
    # 名字输入框
    name = st.text_input("你的尊姓大名：", placeholder="请输入名字（必填）")
    
    # 性别输入框，保留自由发挥的特色
    gender = st.text_input("你的性别（可自由发挥）：", placeholder="例如：男 / 女 / 武装直升机")
    
    # 年龄滑动条
    age = st.slider("你的年龄：", min_value=10, max_value=100, value=18, step=1)
    
    # 提交按钮
    submitted = st.form_submit_button("🔮 立即生成专属分数")

# --- 计算逻辑与结果展示 ---
if submitted:
    # 表单校验
    if not name.strip() or not gender.strip():
        st.warning("⚠️ 别急，请先填完名字和性别哦！", icon="⚠️")
    else:
        # 清理输入数据
        name_clean = name.strip()
        gender_clean = gender.strip()
        
        # 1. 核心逻辑：使用名字、性别、年龄的哈希作为随机种子，保证结果唯一且稳定
        unique_string = f"{name_clean}_{gender_clean}_{age}"
        seed = sum(ord(char) for char in unique_string)
        pseudo_random = random.Random(seed)

        # 2. 基础分数逻辑
        if gender_clean in ["男", "女", "男的", "女的", "男生", "女生"]:
            base_score = pseudo_random.randint(30, 75)
        else:
            base_score = pseudo_random.randint(10, 95)
            
        # 3. 年龄曲线补正
        if 20 <= age <= 35:
            age_modifier = pseudo_random.randint(10, 20)
        elif age < 18 or age > 55:
            age_modifier = pseudo_random.randint(-20, -5)
        else:
            age_modifier = pseudo_random.randint(-5, 10)

        # 4. 最终算分并限制在 0-100
        final_score = base_score + age_modifier
        final_score = max(0, min(100, final_score))

        # --- 结果展示 ---
        st.write("---") # 分割线
        st.subheader("📊 评测结果：")
        
        # 使用 Streamlit 的 metric 组件展示大数字，非常带感
        st.metric(label="你的专属压抑分数", value=f"{final_score} 分")

        # 根据分数显示不同的进度条颜色和评语
        if final_score >= 80:
            st.error("评价：快碎了，建议立刻放下键盘去度个假！ 🚨")
            st.progress(final_score / 100.0) # 进度条
        elif final_score >= 50:
            st.warning("评价：正常成年人的压抑水平，还能再扛扛。 ☕")
            st.progress(final_score / 100.0)
        else:
            st.success("评价：心态稳如老狗，你是懂享受生活的！ 🌴")
            st.progress(final_score / 100.0)

        # 加个小彩蛋，增强娱乐性
        st.info(f"💡 科学分析：这位名叫 **{name_clean}** 的 **{gender_clean}**，目前的状态非常值得关注。")