<template>
  <div class="common-layout">
    <el-container>
      <el-header>
        <el-menu
          :default-active="activeIndex"
          class="el-menu-demo"
          mode="horizontal"
          :ellipsis="false"
          @select="handleSelect"
        >
          <el-menu-item index="0">
            <RouterLink to="/">
              <img
                style="width: 100px"
                src="https://element-plus.org/images/element-plus-logo.svg"
                alt="Element logo"
              />
            </RouterLink>
          </el-menu-item>

          <el-menu-item index="1"><RouterLink to="/">首页</RouterLink></el-menu-item>
          <el-menu-item index="2"><RouterLink to="/">时间线</RouterLink></el-menu-item>
          <el-menu-item index="3"><RouterLink to="/">分类</RouterLink></el-menu-item>
          <el-menu-item index="4"><RouterLink to="/">留言板</RouterLink></el-menu-item>
          <el-menu-item index="5"><RouterLink to="/login">登录</RouterLink></el-menu-item>
        </el-menu>
      </el-header>

      <el-main>
        <RouterView />
      </el-main>

      <el-footer><p>© 2026 - 2026 OurBlog</p></el-footer>
    </el-container>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'

const activeIndex = ref('1')
const handleSelect = (key: string, keyPath: string[]) => {
  console.log(key, keyPath)
}
</script>

<style scoped>
.el-menu--horizontal > .el-menu-item:nth-child(1) {
  margin-right: auto;
}

.el-menu-item img {
  vertical-align: middle;
}

.el-footer {
  text-align: center;
  position: fixed;
  right: 0;
  bottom: 0;
  left: 0;
}

a {
  text-decoration: none;
}
</style>
