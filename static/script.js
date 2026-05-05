document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('generator-form');
    const imageUpload = document.getElementById('image-upload');
    const uploadText = document.getElementById('upload-text');
    const imagePreview = document.getElementById('image-preview');
    const generateBtn = document.getElementById('generate-btn');
    const btnText = generateBtn.querySelector('.btn-text');
    const spinner = generateBtn.querySelector('.spinner');
    
    const resultCard = document.getElementById('result-card');
    const detectedEmotion = document.getElementById('detected-emotion');
    const generatedCaption = document.getElementById('generated-caption');
    const copyBtn = document.getElementById('copy-btn');

    // Image Preview
    imageUpload.addEventListener('change', function() {
        const file = this.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(e) {
                imagePreview.src = e.target.result;
                imagePreview.style.display = 'block';
                uploadText.style.display = 'none';
            }
            reader.readAsDataURL(file);
        } else {
            imagePreview.style.display = 'none';
            uploadText.style.display = 'block';
        }
    });

    // Form Submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // UI State: Loading
        generateBtn.disabled = true;
        btnText.style.display = 'none';
        spinner.style.display = 'block';
        resultCard.style.display = 'none';

        const formData = new FormData(form);

        try {
            const response = await fetch('/api/generate', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            
            if (data.error) {
                alert(data.error);
                return;
            }

            // Populate Result
            detectedEmotion.textContent = data.emotion;
            generatedCaption.textContent = data.caption;
            
            // Show Result Card
            resultCard.style.display = 'block';

        } catch (error) {
            console.error('Error:', error);
            alert('Failed to generate caption. Please try again.');
        } finally {
            // UI State: Reset
            generateBtn.disabled = false;
            btnText.style.display = 'block';
            spinner.style.display = 'none';
        }
    });

    // Copy to Clipboard
    copyBtn.addEventListener('click', () => {
        const captionText = generatedCaption.textContent;
        navigator.clipboard.writeText(captionText).then(() => {
            const originalText = copyBtn.innerHTML;
            copyBtn.innerHTML = '✅ Copied!';
            copyBtn.style.background = 'rgba(46, 204, 113, 0.4)';
            
            setTimeout(() => {
                copyBtn.innerHTML = originalText;
                copyBtn.style.background = 'rgba(255,255,255,0.2)';
            }, 2000);
        }).catch(err => {
            console.error('Failed to copy!', err);
        });
    });
});
