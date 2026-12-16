import gym
import cv2
import tensorflow as tf

# Create environment with rendering enabled
env = gym.make("CartPole-v1", render_mode='rgb_array')

for episode in range(5):
    done = False
    state, _ = env.reset()  # Gym v0.26+ returns (obs, info)

    while not done:
        frame = env.render()  # Returns RGB frame
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)  # Convert for OpenCV
        cv2.imshow('CartPole', frame_bgr)

        if cv2.waitKey(100) & 0xFF == ord('q'):
            break

        # Random action: 0 or 1
        action = int(tf.random.uniform(shape=(), minval=0, maxval=2, dtype=tf.int32).numpy())

        # Updated unpacking for Gym v0.26+
        state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

env.close()
cv2.destroyAllWindows()
