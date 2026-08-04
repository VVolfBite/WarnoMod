from PIL import Image
import os

def create_collage(matrix, image_folder, output_filename):
    """
    根据二维矩阵创建拼接图

    :param matrix: 二维矩阵，元素为图片文件名
    :param image_folder: 图片存放的文件夹路径
    :param output_filename: 输出拼接图的文件名
    """
    # 计算拼接图的宽度和高度
    rows = len(matrix)
    cols = len(matrix[0])

    # 加载所有图片并存储在列表中
    images = []
    max_width = 0
    total_height = 0

    # 读取每一张图片，计算每行的最大宽度和总高度
    for row in matrix:
        row_images = []
        row_height = 0
        row_width = 0
        for image_name in row:
            image_path = os.path.join(image_folder, image_name)
            img = Image.open(image_path)
            row_images.append(img)
            row_width += img.width
            row_height = max(row_height, img.height)
        images.append(row_images)
        max_width = max(max_width, row_width)
        total_height += row_height

    # 创建一个新的空白图像来拼接所有图片
    collage = Image.new('RGB', (max_width, total_height))

    # 将图片按照矩阵拼接
    y_offset = 0
    for row_images in images:
        x_offset = 0
        for img in row_images:
            collage.paste(img, (x_offset, y_offset))
            x_offset += img.width
        y_offset += row_images[0].height  # 每行的高度由第一张图片的高度决定

    # 保存拼接图
    collage.save(output_filename)
    print(f"拼接图已保存为 {output_filename}")

# 示例：假设我们有一个 2x2 的矩阵，每个位置是一个图片文件名
matrix = [
    ['.\\0.27\NATO\M16Young_Engineer_Camouflage_Helmet_Sunglasses.png', 'image2.jpg'],
    ['.\\0.27\PACT\AKM_Atgm_Camouflage_Helmet.png', '.\\0.27\NATO\M16Young_Scout_Camouflage_Cap_Goggles.png']
]

# 指定图片所在的文件夹和输出文件名
image_folder = 'images'  # 图片文件夹路径
output_filename = 'collage.jpg'  # 输出拼接图的文件名

# 创建拼接图
create_collage(matrix, image_folder, output_filename)
