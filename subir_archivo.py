import boto3

def lambda_handler(event, context):
    nombre_bucket = event['body']['bucket']
    ruta_archivo = event['body']['ruta_archivo']
    contenido_texto = event['body']['contenido'] 
    
    s3 = boto3.client('s3')
    
    try:
        s3.put_object(Bucket=nombre_bucket, Key=ruta_archivo, Body=contenido_texto)
        return {
            'statusCode': 200,
            'message': f'Archivo {ruta_archivo} subido exitosamente a {nombre_bucket}'
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'error': str(e)
        }