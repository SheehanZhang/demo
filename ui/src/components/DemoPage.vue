<template>
  <div>
    <h2 style="text-align: center">Demo</h2>
    <div class="container">
      <!-- FastAPI demo -->
      <div class="panel">
        <h2>FastAPI</h2>
        <input v-model="inputText" placeholder="Enter text" />
        <button @click="submitText">Submit</button>
        <div class="response">
          <strong>FastAPI Response:</strong>
          <pre>{{ fastapiResponse }}</pre>
        </div>
      </div>

      <!-- ArchiCAD demo -->
      <div class="panel">
        <h2>ArchiCAD</h2>
        <div class="input-group">
          <input v-model.number="wallBegX" placeholder="Start X" />
          <input v-model.number="wallBegY" placeholder="Start Y" />
        </div>
        <div class="input-group">
          <input v-model.number="wallEndX" placeholder="End X" />
          <input v-model.number="wallEndY" placeholder="End Y" />
        </div>

        <button @click="createWall" class="archicad-button">Create a Wall</button>
        <div class="response">
          <strong>Wall Attributes:</strong>
          <pre>{{ archicadResponse }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name:"DemoPage",
  data() {
    return {
      inputText: "",
      fastapiResponse: "",
      archicadResponse: "",
      wallBegX: 10.0,
      wallBegY: 10.0,
      wallEndX: 15.0,
      wallEndY: 10.0,
    };
  },
  methods: {
    async submitText() {
      try {
        const res = await fetch("http://127.0.0.1:8000/demo", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ text: this.inputText }),
        });
        const data = await res.json();
        this.fastapiResponse = JSON.stringify(data, null, 2);
      } catch (err) {
        this.fastapiResponse = "Error: " + err;
      }
    },

    async createWall() {
      try {
        // 修改 createWall 方法以发送坐标数据
        const res = await fetch("http://127.0.0.1:8000/create-wall", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          // 在请求体中发送新数据
          body: JSON.stringify({
            begX: this.wallBegX,
            begY: this.wallBegY,
            endX: this.wallEndX,
            endY: this.wallEndY,
          }),
        });
        const data = await res.json();
        this.archicadResponse = JSON.stringify(data, null, 2);
      } catch (err) {
        this.archicadResponse = "Error: " + err;
      }
    },
  },
};
</script>

<style>
.container {
  display: flex;
  justify-content: center;
  align-items: flex-start;
  margin: 20px;
}

.panel {
  width: 320px;
  height: 650px;
  background-color: #fafafa;
  border: 1px solid #ccc;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  align-items: center; 
}


input {
  width: 70%;
  padding: 8px;
  margin-bottom: 8px;
}
button {
  margin-left: 5px;
  padding: 8px 12px;
  cursor: pointer;
  background-color: #409eff;
  color: white;
  border: none;
  border-radius: 4px;
}
button:hover {
  background-color: #66b1ff;
}

.response {
  margin-top: 15px;
  display: flex;
  flex-direction: column;
  align-items: center;
}

pre {
  width: 300px;
  height: 300px;
  overflow: auto;
  background-color: #f0f0f0;
  padding: 10px;
  white-space: pre-wrap;
  word-wrap: break-word;
  border-radius: 6px;
  text-align: left;
}

.invisible-input {
  visibility: hidden;
  width: 70%;
  padding: 8px;
  margin-bottom: 8px;
}
</style>