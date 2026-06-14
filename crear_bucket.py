import boto3

def lambda_handler(event, context):
    # La integración lambda inyecta el JSON en event['body']
    nombre_bucket = event['body']['bucket']
    
    s3 = boto3.client('s3')
    
    try:
        s3.create_bucket(Bucket=nombre_bucket)
        return {
            'statusCode': 200,
            'message': f'Bucket {nombre_bucket} creado exitosamente'
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'error': str(e)
        }